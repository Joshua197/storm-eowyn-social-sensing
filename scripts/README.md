# Analysis and Validation Scripts (`scripts/`)

| Script | Runs Offline Without Raw Data? | Purpose |
| :--- | :--- | :--- |
| `reproduce_spatial_and_decay_models.py` | Yes (uses `../supplements/*.csv`) | Fits all location-level quasi-binomial spatial GLMs in Table 2 (reported to 3 decimal places with two-sided *t*-test *p*-values) and the 14-observation Poisson log-linear restoration thread-decay interaction model in Section 5.4. |
| `generate_paper_figures_roi.py` | Requires secure `rfr_data` environment | Executes the full deterministic filtering, Republic of Ireland gazetteer matching, and plotting pipeline inside the approved secure environment to generate Figures 1 to 6 and `Table2_ROI_sensitivity.csv`. |
| `validate_impacts_and_spatial_aihpc.py` | Yes, with `--selftest` | Terminal/notebook blinded audit interface for labelling the stratified `N = 200` post-onset impact sample and computing design-weighted precision, recall, specificity, and misclassification-adjusted spatial bounds. |
| `validate_locations_roi_aihpc.py` | Yes, with `--selftest` | Terminal/notebook audit interface for verifying the stratified `N = 150` Republic of Ireland geocoded sample across candidate reports and general storm posts. |
