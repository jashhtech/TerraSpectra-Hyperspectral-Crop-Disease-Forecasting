# TerraSpectra - Final Project Report

**Project:** TerraSpectra - Hyperspectral Crop Disease Forecasting
**Report date:** 1 December 2026
**Branch:** vridhi
**Prepared by:** Vridhi

---

## 1. Project Overview

TerraSpectra is a crop monitoring and disease/stress analysis project intended to use spectral data analysis, preprocessing, machine learning and geospatial visualization.

The proposed workflow consists of:

1. Dataset acquisition and metadata inspection.
2. Data quality assessment and preprocessing.
3. Exploratory Data Analysis (EDA).
4. Principal Component Analysis (PCA).
5. CNN-based crop condition classification.
6. Model evaluation and comparison.
7. API-based prediction and GIS visualization.

The project has established reusable software components and documentation for several stages. However, the final dataset selection and access to compatible raw data remain unresolved. Therefore, dataset-specific scientific results and forecasting performance are not claimed.

## 2. Project Structure and Contributions

### 2.1 Vridhi - EDA and Data Quality

Implemented and documented:

- `src/eda_utils.py`
- `src/data_qa.py`
- `notebooks/01_eda.ipynb`
- `tests/test_eda_utils.py`
- `tests/test_data_qa.py`
- `docs/eda_methodology.md`
- `docs/eda_checklist.md`

The utilities support input validation, data quality summaries, band visualization, spectral signature plotting, scaling, PCA, explained variance visualization and classification evaluation.

### 2.2 Hepsiba - Dataset and Preprocessing

The reviewed branch contains dataset inventory, metadata, validation and preprocessing utilities.

The branch documentation reports a UAV multispectral maize candidate with:

- 1,792 image-mask pairs.
- Six image channels.
- 224 × 224 image patches.
- 224 × 224 masks.
- 96 empty masks.

These are reported branch results and have not been independently reproduced from the raw archive in the Vridhi working branch.

The meaning and usability of the sixth Alpha channel require confirmation. The final dataset selection also remains pending.

Separate wheat metadata describes durum wheat samples and VNIR/SWIR measurements. These records must not be combined with the maize candidate without an approved dataset decision.

### 2.3 Shekhar - Model Pipeline

The reviewed branch contains:

- Baseline CNN implementation.
- 3D-CNN implementation.
- Dataset loader.
- Training and evaluation scripts.
- Model comparison script.
- Synthetic model tests.

The baseline configuration expects 200 input channels, while the Hepsiba maize candidate is documented as six-channel data. These formats are not directly compatible.

The audit also identified configuration and checkpoint inconsistencies, use of training data in the 3D-CNN evaluation script, and missing dataset/checkpoint artifacts.

Actual model training and final test-set performance were not independently verified.

### 2.4 Jaswanth - Backend and Frontend

The reviewed branch contains a FastAPI backend and React GIS dashboard.

Implemented backend routes:
- GET /
- GET /health

The API contract documents POST /inference/predict, but this route was not present in the inspected backend implementation.

The frontend dashboard checks backend health and displays a GIS map. The map contains hard-coded demonstration polygons for Fungal Blight and Leaf Spot.

These polygons are not verified disease observations or model-generated predictions.

The frontend API service imports Axios, which was not listed as a direct dependency in the inspected package.json.

## 3. Methodology and Implemented Utilities

### 3.1 Data Inspection and Quality Assurance

The Vridhi utilities support:

- Cube dimensionality validation.
- Data quality reporting.
- Class balance summaries.
- Dataset split summaries.
- Invalid-value and consistency checks.

### 3.2 Preprocessing

The available workflow supports:

- Fitting a scaler on training data.
- Transforming other data using the fitted scaler.
- Cube normalization.
- Fitting PCA on training data.
- Transforming data using the fitted PCA model.

Fitting transformations on training data only is intended to reduce information leakage during evaluation.

### 3.3 Exploratory Data Analysis

Implemented functions support:

- Spectral band visualization.
- Pixel spectral signature plotting.
- Data quality summaries.
- PCA variance visualization.

The notebook imports the EDA utilities, but dataset-specific plots and interpretations remain pending raw data availability.

### 3.4 Classification Evaluation

The evaluation utilities support:

- Accuracy.
- Precision.
- Recall.
- F1-score.
- Confusion matrix.
- Multiple-class evaluation.
- Handling of missing predicted classes.

These functions provide evaluation capability. They do not establish model performance without verified predictions and labels.

## 4. Software Testing Results

The Vridhi branch test suite was executed using:

`python -m pytest -q`

Results:

- Tests passed: 23
- Tests failed: 0
- Warnings: 3
- Execution time: 4.55 seconds

The three warnings relate to Matplotlib attempting to display figures using a non-interactive FigureCanvasAgg backend.

The passing tests establish that the tested software utilities execute successfully under the test conditions. They do not establish real-world disease classification performance.

## 5. Dataset Availability and Verification

The Vridhi branch contains reference material:

- `data/reference/maize_candidate/dataset_summary.json`
- `data/reference/wheat_metadata/Data_description.csv`
- `data/reference/wheat_metadata/VNIR_data.csv`
- `data/reference/wheat_metadata/SWIR_data.csv`

The inspected working branch does not contain the actual raw image/cube dataset required for dataset-specific EDA and PCA.

The following decisions and files remain pending:

- Formal approval of the project dataset.
- Access to the corresponding raw data files.
- Confirmation of spectral band definitions and wavelengths.
- Confirmation of class labels and label mapping.
- Confirmation of the Alpha channel meaning for the maize candidate.
- Verification of the wheat ENVI binary data if wheat analysis is selected.

The maize and wheat references represent distinct candidates and must remain separate until the dataset is approved.

## 6. Integration Audit Findings

### 6.1 Dataset and Preprocessing

The Hepsiba audit documents dataset validation and preprocessing code, but the raw archive was not available in the inspected branch inventory.

### 6.2 Model Pipeline

The Shekhar audit identified:

- Duplicate `data` keys in the YAML configuration.
- A missing `file_path` key expected by baseline training.
- Inconsistent 3D-CNN checkpoint filenames.
- Missing checkpoint-directory creation in baseline training.
- Evaluation using the training dataset in the inspected 3D-CNN script.
- Missing test data and model checkpoints.
- Synthetic tests rather than real dataset performance tests.

### 6.3 Backend and GIS Dashboard

The Jaswanth audit identified:

- Health endpoint implemented.
- Inference endpoint documented but not implemented.
- Frontend health check implemented.
- No live inference request in the inspected dashboard.
- Hard-coded demonstration map polygons.
- Axios dependency declaration requiring verification.

These findings describe the inspected branch version and should be rechecked if the team subsequently updates its implementation.

## 7. Current Results and Evidence

### Verified software evidence

- EDA and data QA utilities are present.
- Notebook imports of the utilities were successful.
- Automated tests: 23 passed, 0 failed.
- Team branch audits have been documented in the Vridhi branch.
- Git working tree was clean at the last recorded verification.

### Dataset and model evidence

The maize candidate summary reports 1,792 matched image-mask pairs. This result remains a team-reported dataset summary rather than an independently reproduced result.

No final model accuracy, precision, recall, F1-score, trained checkpoint performance, disease prediction map or acreage estimate is claimed.

No completed dataset-specific PCA or spectral interpretation is available in the inspected Vridhi notebook and figures directory.

## 8. Limitations

1. Final dataset selection is unconfirmed.
2. Compatible raw dataset files are not available in the inspected working branch.
3. The maize candidate is multispectral and must not automatically be described as hyperspectral.
4. Spectral bands, wavelength information and Alpha channel meaning require confirmation.
5. The model input requirements are not yet compatible with the documented six-channel maize candidate.
6. Model training and held-out test evaluation remain unverified.
7. The inspected backend does not implement the documented inference endpoint.
8. GIS polygons are demonstration data, not verified predictions.
9. Geospatial alignment and coordinate reference system require validation.
10. Acreage estimates require suitable spatial resolution and georeferencing.
11. Disease forecasting requires suitable temporal observations and outcome labels; a single-date classification result alone would not establish forecasting capability.

## 9. Future Work

- Confirm the approved dataset and its source/license.
- Obtain the complete raw dataset and matching metadata.
- Validate spectral dimensions, wavelengths and class definitions.
- Complete dataset-specific EDA and PCA.
- Generate and document actual spectral and statistical figures.
- Resolve model input compatibility.
- Correct model configuration and checkpoint inconsistencies.
- Train and evaluate models using a verified held-out test set.
- Implement and test the inference API.
- Connect the GIS dashboard to verified prediction outputs.
- Validate spatial reference and resolution before calculating affected acreage.
- Complete final demonstration and presentation material.

## 10. Conclusion

TerraSpectra has established a software foundation for data quality assessment, preprocessing, EDA, PCA and classification evaluation. The team has also developed preliminary model and GIS dashboard components, whose integration constraints have been documented through branch audits.

The Vridhi test suite passed all 23 tests. However, the absence of an approved and accessible raw dataset prevents completion of reproducible dataset-specific analysis and final model evaluation.

The project should therefore be presented as a partially implemented crop monitoring and disease analysis prototype with documented software capabilities and clearly identified integration requirements. Scientific findings, disease forecasting performance and geospatial acreage claims must be added only after verification using approved data and trained model outputs.
