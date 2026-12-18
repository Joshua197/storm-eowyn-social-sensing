"""
Standalone verification of the location-level quasi-binomial regressions (Table 2)
and the 14-observation Poisson / Negative Binomial restoration thread-decay models
(Section 5.4) from non-identifying aggregate tables.
"""
import os
import numpy as np
import pandas as pd
from scipy import special, stats, optimize

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUPP = os.path.join(ROOT, "supplements")


def fit_quasibinomial(df, k_col="k", n_col="n", gust_col="gust_kt", urban_col="urban", terms=("gust10", "urban", "logn")):
    d = df[df[n_col] > 0].copy()
    cols = {
        "gust10": (d[gust_col].astype(float) - d[gust_col].astype(float).mean()) / 10.0,
        "urban": d[urban_col].astype(float),
        "logn": np.log(d[n_col].astype(float)) - np.log(d[n_col].astype(float)).mean(),
    }
    active = [t for t in terms if not (t == "urban" and d[urban_col].nunique() < 2)]
    X = np.column_stack([np.ones(len(d))] + [cols[t].values for t in active])
    dfr = len(d) - X.shape[1]
    y, n = d[k_col].values.astype(float), d[n_col].values.astype(float)
    b = np.zeros(X.shape[1])
    for _ in range(200):
        eta = np.clip(X @ b, -25.0, 25.0)
        mu = special.expit(eta)
        W = np.maximum(n * mu * (1.0 - mu), 1e-12)
        z = eta + (y - n * mu) / W
        bn = np.linalg.pinv(X.T @ (W[:, None] * X)) @ (X.T @ (W * z))
        if np.max(np.abs(bn - b)) < 1e-11:
            b = bn
            break
        b = bn
    eta = np.clip(X @ b, -25.0, 25.0)
    mu = special.expit(eta)
    V = np.maximum(n * mu * (1.0 - mu), 1e-12)
    r = (y - n * mu) / np.sqrt(V)
    cov = np.linalg.pinv(X.T @ (V[:, None] * X))
    phi = float((r ** 2).sum() / dfr)
    se = float(np.sqrt(cov[1, 1] * max(1.0, phi)))
    tq = stats.t.ppf(0.975, dfr)
    return dict(
        areas=len(d), posts=int(n.sum()), candidates=int(y.sum()),
        OR=round(float(np.exp(b[1])), 3),
        lo=round(float(np.exp(b[1] - tq * se)), 3),
        hi=round(float(np.exp(b[1] + tq * se)), 3),
        p=round(float(2 * stats.t.sf(abs(b[1] / se), dfr)), 3),
        phi=round(phi, 3),
    )


def fit_poisson_loglinear(X, y):
    b = np.zeros(X.shape[1])
    for _ in range(200):
        eta = np.clip(X @ b, -20.0, 20.0)
        mu = np.exp(eta)
        z = eta + (y - mu) / np.maximum(mu, 1e-12)
        bn = np.linalg.pinv(X.T @ (mu[:, None] * X)) @ (X.T @ (mu * z))
        if np.max(np.abs(bn - b)) < 1e-11:
            b = bn
            break
        b = bn
    mu = np.exp(np.clip(X @ b, -20.0, 20.0))
    cov = np.linalg.pinv(X.T @ (mu[:, None] * X))
    se = np.sqrt(np.diag(cov))
    dev = float(2.0 * np.sum(np.where(y > 0, y * np.log(y / mu), 0.0) - (y - mu)))
    df_res = len(y) - X.shape[1]
    ll = float(np.sum(y * np.log(mu) - mu - special.gammaln(y + 1.0)))
    return dict(b=b, se=se, cov=cov, dev=dev, df=df_res, ll=ll)


if __name__ == "__main__":
    gaz = pd.read_csv(os.path.join(SUPP, "S5_roi_gazetteer_64.csv"))
    d37 = gaz[gaz["in_primary_37"] == 1].rename(columns={
        "n_posts_primary37": "n",
        "k_candidates_primary37": "k",
        "era5_peak_gust_24jan_kt": "gust_kt",
        "urban_indicator": "urban",
    }).copy()
    cty26 = pd.read_csv(os.path.join(SUPP, "Table_26_ROI_counties_aggregate.csv")).rename(columns={
        "n_posts": "n", "k_candidates": "k", "era5_county_mean_gust_kt": "gust_kt", "city_county": "urban",
    })

    print("=== 1. LOCATION-LEVEL QUASI-BINOMIAL REGRESSIONS (3 DECIMAL PLACES) ===")
    galway_areas = {"galway", "connemara", "athenry", "tuam", "clifden"}
    d_cells = (
        d37.assign(_wn=d37["gust_kt"] * d37["n"])
        .groupby("era5_025_cell", as_index=False)
        .agg(_wn=("_wn", "sum"), n=("n", "sum"), k=("k", "sum"), urban=("urban", "max"))
    )
    d_cells["gust_kt"] = d_cells["_wn"] / d_cells["n"]
    specs = [
        ("Primary model, Eq. (1) (37 ROI areas)", fit_quasibinomial(d37)),
        ("Unadjusted model (gust only)", fit_quasibinomial(d37, terms=("gust10",))),
        ("Gust + urban (omit log n_i)", fit_quasibinomial(d37, terms=("gust10", "urban"))),
        ("Areas with >= 5 posts (26 areas)", fit_quasibinomial(d37[d37["n"] >= 5])),
        ("Merged 0.25-deg ERA5 grid cells (34 cells)", fit_quasibinomial(d_cells)),
        ("All 26 ROI counties (county-mean gust)", fit_quasibinomial(cty26)),
        ("Exclude County Galway (32 areas)", fit_quasibinomial(d37[~d37["gazetteer_area"].isin(galway_areas)])),
    ]
    for label, res in specs:
        print(f"  {label:44s}: areas={res['areas']:2d}, posts={res['posts']:3d} | "
              f"OR = {res['OR']:.3f} ({res['lo']:.3f}--{res['hi']:.3f}), p = {res['p']:.3f}")

    print("\n=== 2. 14-OBSERVATION POISSON RESTORATION THREAD-DECAY INTERACTION MODEL ===")
    r7 = pd.read_csv(os.path.join(SUPP, "Table_7day_restoration_threads.csv"))
    d_vec = np.concatenate([r7["days_since_landfall"].values, r7["days_since_landfall"].values]).astype(float)
    is_pow = np.concatenate([np.zeros(len(r7)), np.ones(len(r7))])
    y14 = np.concatenate([r7["nonpower_physical_damage_threads"].values, r7["power_outage_threads"].values]).astype(float)
    X14 = np.column_stack([np.ones(len(y14)), d_vec, is_pow, d_vec * is_pow])
    X14_null = np.column_stack([np.ones(len(y14)), d_vec, is_pow])

    m14 = fit_poisson_loglinear(X14, y14)
    m14_0 = fit_poisson_loglinear(X14_null, y14)
    z_int = m14["b"][3] / m14["se"][3]
    p_wald = float(2 * stats.norm.sf(abs(z_int)))
    p_lrt = float(stats.chi2.sf(2.0 * (m14["ll"] - m14_0["ll"]), df=1))
    b_np = m14["b"][1]
    b_pw = m14["b"][1] + m14["b"][3]
    esb_ols = stats.linregress(r7["days_since_landfall"].values, np.log(r7["esb_customers_off_thousands"].values))
    print(f"  Non-power physical-damage slope: {b_np:+.3f}/day ({100*(np.exp(b_np)-1):+.1f}%/day)")
    print(f"  Power-outage thread slope      : {b_pw:+.3f}/day ({100*(np.exp(b_pw)-1):+.1f}%/day)")
    print(f"  Interaction (Day x Power)      : {m14['b'][3]:+.3f}/day (SE = {m14['se'][3]:.3f}), Wald p = {p_wald:.3f}, LRT p = {p_lrt:.3f}")
    print(f"  ESB reference customer decay   : {esb_ols.slope:+.3f}/day ({100*(np.exp(esb_ols.slope)-1):+.1f}%/day)")
