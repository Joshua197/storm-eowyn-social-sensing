# Observing Windstorm Impacts from Social Media: Storm Éowyn (2025)

Reproducible analysis code, keyword and exclusion definitions, curated Republic of Ireland gazetteer, manual audit annotation protocols, and non-identifying aggregate tables accompanying:

> **Observing windstorm impacts from social media: a comparison with ERA5 surface gusts across Ireland for Storm Éowyn (2025)**
> Joshua Musau, Debjit Majumder, Tom Hanratty, Thomas Brendan Murphy, and Michael Salter-Townshend
> *UCD School of Mathematics and Statistics, University College Dublin & Met Éireann*

## Repository Files and Descriptions

### 1. Analysis and Validation Scripts (`scripts/`)

| File | Manuscript Link | Description |
| :--- | :--- | :--- |
| [`scripts/reproduce_spatial_and_decay_models.py`](scripts/reproduce_spatial_and_decay_models.py) | Table 2, Sec. 5.4, Sec. 5.5 | Reproduces all location-level quasi-binomial spatial regressions (at 3 decimal places with two-sided *t*-test *p*-values) and the 14-observation Poisson log-linear restoration thread-decay interaction model directly from the aggregate CSV tables. |
| [`scripts/generate_paper_figures_roi.py`](scripts/generate_paper_figures_roi.py) | Figs. 1 to 6, Table 2 | End-to-end pipeline script executed inside the approved secure analysis environment to generate manuscript Figures 1 to 6 and `Table2_ROI_sensitivity.csv`. |
| [`scripts/validate_impacts_and_spatial_aihpc.py`](scripts/validate_impacts_and_spatial_aihpc.py) | Sec. 4.4, Sec. 5.1, Supp. S6 | Blinded three-stratum manual impact-classification audit interface (`N = 200` post-onset records; includes an offline `--selftest` mode on synthetic data). |
| [`scripts/validate_locations_roi_aihpc.py`](scripts/validate_locations_roi_aihpc.py) | Sec. 4.3, Sec. 5.2, Supp. S6 | Stratified Republic of Ireland location-resolution audit interface (`N = 150` geocoded records; includes an offline `--selftest` mode on synthetic data). |

### 2. Supporting Information and Aggregate Datasets (`supplements/`)

| File | Manuscript Link | Description |
| :--- | :--- | :--- |
| [`supplements/S3_keyword_groups_26.csv`](supplements/S3_keyword_groups_26.csv) | Supp. S3, Table S1 | Summary of all 26 storm and impact regular-expression keyword groups (879 pattern branches), corpus match counts, filter roles, and representative stems. |
| [`supplements/S3_strict_impact_patterns.json`](supplements/S3_strict_impact_patterns.json) | Supp. S3 | Exact regular expressions for the seven targeted post-onset physical-damage and service-disruption impact patterns. |
| [`supplements/S4_deterministic_exclusion_rules.json`](supplements/S4_deterministic_exclusion_rules.json) | Supp. S4, Table S2 | Sequential evaluation order, exact regular expressions, and post-onset removal counts for the six deterministic exclusion rules. |
| [`supplements/S5_roi_gazetteer_64.csv`](supplements/S5_roi_gazetteer_64.csv) | Supp. S5, Table S3 | Curated 64-entry Republic of Ireland gazetteer with coordinates, ERA5 peak 10 m gusts on 24 January 2025, urban indicator, and aggregate post/candidate counts across the 37 primary regression areas ($n_i \ge 3$). |
| [`supplements/S5_studied_roi_subreddits_34.csv`](supplements/S5_studied_roi_subreddits_34.csv) | Sec. 4.1, Supp. S5 | List of the 34 studied Republic of Ireland national, city, county, and regional town subreddits and their tier classifications. |
| [`supplements/S6_audit_annotation_summary.csv`](supplements/S6_audit_annotation_summary.csv) | Sec. 4.4, Supp. S6, Table S4 | Sampling design, fixed RNG seeds, stratum population sizes, audited sample counts, and primary precision/accuracy estimates for both manual audits. |
| [`supplements/Table2_ROI_sensitivity_3dec.csv`](supplements/Table2_ROI_sensitivity_3dec.csv) | Table 2 | Complete quasi-binomial spatial sensitivity table reported to three decimal places with confidence intervals and *p*-values. |
| [`supplements/Table_26_ROI_counties_aggregate.csv`](supplements/Table_26_ROI_counties_aggregate.csv) | Table 2, Sec. 5.5 | Non-identifying aggregate post counts, candidate impact report counts, and county-mean/max ERA5 gusts across all 26 Republic of Ireland counties. |
| [`supplements/Table_7day_restoration_threads.csv`](supplements/Table_7day_restoration_threads.csv) | Fig. 5d, Sec. 5.4 | Daily ESB Networks disconnected customer totals alongside active Reddit power-outage, utility-disruption, and non-power physical-damage thread counts (24 to 30 January 2025). |

### 3. Root Configuration Files

| File | Description |
| :--- | :--- |
| [`requirements.txt`](requirements.txt) | Minimal Python package dependencies (`numpy`, `pandas`, `scipy`, `matplotlib`) required to run the reproduction and self-test scripts. |
| [`LICENSE`](LICENSE) | Standard open-source MIT License covering the code and scripts in this repository. |
| [`.gitignore`](.gitignore) | Excludes Python cache directories and prevents accidental staging of encrypted or raw data files. |

## Quick Verification (No Raw Reddit Data Required)

```bash
pip install -r requirements.txt
python scripts/reproduce_spatial_and_decay_models.py
python scripts/validate_impacts_and_spatial_aihpc.py --selftest
python scripts/validate_locations_roi_aihpc.py --selftest
```

## Data Access and Ethics Compliance

Reddit data were accessed through the approved **Reddit for Researchers** programme. University College Dublin Human Research Ethics Committee granted study approval (`271-LS-LRSD-26-Musau-Townshend`) for this work, which meets the criteria for a low-risk study involving secondary data. In accordance with platform terms and privacy protections, raw Reddit posts, comments, usernames, and record-level annotations are never stored in this repository; only deterministic pipeline code and non-identifying aggregates are shared.

## Acknowledgements

This work was funded by the UCD-Met Éireann Research Professorship Programme (`28-UCDNWPAI`) and acknowledges partial support from Taighde Éireann (Research Ireland) under Grant number `23/RC/13506` at Rinn Artificial Intelligence. This research was conducted in the AIMSIR Centre, a joint research centre of University College Dublin and Met Éireann.
