# Supporting Information and Aggregate Datasets (`supplements/`)

All files in this folder contain deterministic rules, public meteorological/geographic reference metadata, or non-identifying aggregate counts. No raw Reddit text, post identifiers, or usernames are included.

| File | Format | Description |
| :--- | :--- | :--- |
| `S3_keyword_groups_26.csv` | CSV | The 26 thematic regular-expression keyword groups (879 pattern branches), matched record counts across the 15-day corpus (`N = 8,169`), Stage-1 filter roles, and example stems (Supporting Information S3, Table S1). |
| `S3_strict_impact_patterns.json` | JSON | Exact regular-expression strings for the seven supplementary post-onset physical-damage and service-disruption patterns (Supporting Information S3). |
| `S4_deterministic_exclusion_rules.json` | JSON | Ordered regular expressions and post-onset removal counts for the six deterministic exclusion rules: `historical`, `hypothetical`, `advisory`, `hearsay`, `indirect_data`, and `humour` (Supporting Information S4, Table S2). |
| `S5_roi_gazetteer_64.csv` | CSV | Curated 64-entry Republic of Ireland gazetteer with latitude, longitude, nearest `0.25 deg` ERA5 cell, 24 January 2025 peak 10 m gust (kt), urban indicator, and aggregate counts for the 37 primary regression areas with $n_i \ge 3$ (Supporting Information S5, Table S3). |
| `S5_studied_roi_subreddits_34.csv` | CSV | The 34 studied Republic of Ireland subreddits across national (5), city (5), and county/town (24) tiers (Section 4.1, Supporting Information S5). |
| `S6_audit_annotation_summary.csv` | CSV | Stratified sampling frame, RNG seeds, coding rules, and primary accuracy/precision results for the location (`N = 150`) and post-onset impact (`N = 200`) audits (Supporting Information S6, Table S4). |
| `Table2_ROI_sensitivity_3dec.csv` | CSV | Full spatial quasi-binomial sensitivity results corresponding to Table 2 in the manuscript (3 decimal places and *p*-values). |
| `Table_26_ROI_counties_aggregate.csv` | CSV | County-level aggregate geocoded storm posts, candidate impact reports, and ERA5 county-mean and county-maximum gusts across all 26 Republic of Ireland counties. |
| `Table_7day_restoration_threads.csv` | CSV | Seven-day ESB Networks customers-without-supply series and daily active Reddit thread counts by damage category from 24 to 30 January 2025 (Section 5.4, Figure 5d). |
