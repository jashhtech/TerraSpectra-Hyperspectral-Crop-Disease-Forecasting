# TerraSpectra - Integration and Completion Checklist

**Last updated:** 1 December 2026
**Maintained on:** vridhi

## 1. Dataset and Metadata - Hepsiba

- [x] Dataset inventory documentation reviewed
- [x] Dataset validation code reviewed
- [x] Preprocessing code reviewed
- [x] Maize candidate summary reviewed
- [x] Wheat metadata references copied selectively
- [ ] Final project dataset formally approved
- [ ] Raw dataset archive made available
- [ ] Maize Alpha channel meaning confirmed
- [ ] Class labels and mapping verified
- [ ] Spectral wavelengths and band definitions verified
- [ ] Dataset source and license confirmed

## 2. EDA and Data Quality - Vridhi

- [x] EDA utility module implemented
- [x] Data QA utility module implemented
- [x] Notebook created
- [x] Automated tests implemented
- [x] EDA methodology documented
- [x] EDA checklist documented
- [x] Notebook utility imports verified
- [ ] Actual dataset loaded
- [ ] Dataset-specific quality report generated
- [ ] Spectral band visualizations generated
- [ ] Spectral signatures generated
- [ ] PCA fitted on approved data
- [ ] Explained variance figures generated
- [ ] Final scientific interpretations reviewed

## 3. Model Pipeline - Shekhar

- [x] Baseline CNN code reviewed
- [x] 3D-CNN code reviewed
- [x] Dataset loader reviewed
- [x] Training and evaluation scripts reviewed
- [x] Synthetic model tests reviewed
- [ ] Duplicate YAML data key corrected
- [ ] Baseline configuration key corrected
- [ ] Checkpoint naming made consistent
- [ ] Checkpoint directory creation verified
- [ ] Separate held-out test dataset provided
- [ ] Model input channels aligned with approved dataset
- [ ] Training reproducibly executed
- [ ] Final test metrics independently verified
- [ ] Model comparison completed on the same test split

## 4. Backend and GIS - Jaswanth

- [x] FastAPI implementation reviewed
- [x] Health endpoint identified
- [x] API contract reviewed
- [x] Frontend dashboard reviewed
- [x] GIS demonstration polygons identified
- [ ] Inference endpoint implemented
- [ ] Axios dependency verified and declared
- [ ] Backend inference tested
- [ ] Frontend connected to live inference
- [ ] Real prediction output connected to GIS map
- [ ] Coordinate reference system verified
- [ ] Spatial resolution verified
- [ ] Acreage calculation validated, if supported

## 5. Documentation and Presentation

- [x] Weekly progress reports reviewed
- [x] EDA methodology documented
- [x] Team audit documents added
- [x] Consolidated final report created
- [x] Final report pushed to GitHub
- [x] Presentation speaking notes drafted
- [ ] Final presentation slides prepared
- [ ] Actual dashboard screenshots captured
- [ ] Final figures inserted after dataset verification
- [ ] Team handoffs reviewed for subsequent changes
- [ ] Final report updated with verified results

## 6. Final Verification

- [x] Vridhi automated test suite: 23 passed
- [x] No test failures in recorded run
- [x] Branch audit documents committed
- [x] Final report commit pushed
- [ ] Latest team branch updates re-audited
- [ ] Final repository status checked
- [ ] Presentation and report reviewed together

## 7. Evidence and Reporting Rules

- Do not report team-reported dataset counts as independently verified.
- Do not invent model accuracy, precision, recall or F1-score.
- Do not present demonstration map polygons as actual predictions.
- Do not combine maize and wheat metadata.
- Do not claim forecasting performance without suitable temporal data.
- Do not estimate acreage without validated geospatial resolution and alignment.

## Overall Status

Software utilities, tests, documentation and initial branch audits are available.

Dataset-specific analysis, final model evaluation and live prediction integration remain pending verification and required artifacts.
