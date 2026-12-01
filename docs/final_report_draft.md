# TerraSpectra - Final Project Report Draft

## 1. Project Overview

TerraSpectra is a crop monitoring and disease/stress analysis prototype designed around spectral data analysis, preprocessing, machine learning and geospatial visualization.

The intended workflow is:

1. Dataset acquisition and metadata inspection.
2. Data quality checks and preprocessing.
3. Exploratory Data Analysis (EDA) and Principal Component Analysis (PCA).
4. CNN-based crop condition classification.
5. Model evaluation and comparison.
6. API-based prediction and GIS visualization.

The current implementation and dataset limitations are documented separately below.

## 2. Methodology

### 2.1 Data Inspection and Quality Assurance

The project includes utilities for validating input cubes and examining data quality.

The data QA workflow includes:
- Class balance reporting.
- Dataset split summaries.
- Input shape validation.
- Checks for invalid or inconsistent data.

### 2.2 Preprocessing

The preprocessing workflow includes:
- Fitting a scaler using training data.
- Transforming validation and test data using the fitted scaler.
- Normalizing input cubes.
- Applying PCA using training-fitted transformations.
- Transforming data using the fitted PCA model.

This approach is intended to prevent information leakage from validation and test data.

### 2.3 Exploratory Data Analysis

EDA utilities support:
- Band visualization.
- Spectral signature plotting.
- Data quality summaries.
- PCA variance visualization.

Actual dataset-specific figures and interpretations must be added after the final dataset is confirmed and inspected.

### 2.4 Model Evaluation

The evaluation utilities support:
- Accuracy.
- Precision.
- Recall.
- F1-score.
- Confusion matrix.
- Classification evaluation for multiple classes.

These utilities provide evaluation functionality; they do not establish final model performance without verified predictions from a trained model.

## 3. Current Implementation Evidence

The Vridhi branch contains:
- `src/eda_utils.py`
- `src/data_qa.py`
- `notebooks/01_eda.ipynb`
- `tests/test_eda_utils.py`
- `tests/test_data_qa.py`

The latest local test execution completed with:
- 23 tests passed.
- 0 failed tests.
- 3 Matplotlib non-interactive display warnings.

These results establish successful execution of the current automated tests, not final dataset or model validation.

## 4. Results

### 4.1 Software Testing Results

The current automated test suite passed all 23 tests.

### 4.2 Dataset-Specific Results

Final dataset-specific EDA, PCA, class distribution, and model evaluation results are pending.

The team dataset branch contains a summary JSON reporting 1,792 matched image-mask pairs for a UAV multispectral maize candidate. However, the final dataset selection and reproducibility of this result still require confirmation.

No final model accuracy, precision, recall, F1-score, or disease forecasting performance is claimed in this report.

## 5. Limitations

1. Final dataset selection is not yet confirmed.
2. Actual dataset files and metadata require reproducible verification.
3. The UAV Maize candidate is multispectral and must not automatically be treated as hyperspectral.
4. Model input compatibility and class mapping require confirmation.
5. Final trained model metrics and checkpoint verification are pending.
6. Geospatial prediction alignment requires validation.
7. A single-date healthy/stressed classifier does not establish future disease forecasting.

## 6. Future Work

- Finalize and verify the dataset source and license.
- Complete dataset-specific EDA and PCA.
- Generate final spectral and statistical figures.
- Verify model predictions and class-wise evaluation metrics.
- Compare baseline and improved model results using the same test split.
- Validate geospatial alignment of prediction outputs.
- Complete API and dashboard integration testing.
- Prepare final presentation and demonstration material.

## 7. Conclusion

The project has established reusable EDA, preprocessing, PCA, data QA and evaluation utilities with automated test coverage.

The next stage is to connect these utilities to a confirmed dataset and verified model outputs. Final scientific conclusions and forecasting claims will be included only when supported by reproducible evidence.

## 8. Notebook Execution Audit - 1 December 2026

The existing notebook `notebooks/01_eda.ipynb` was inspected.

### Observations

1. The notebook contains a dataset file inventory cell.
2. The local data directory returned no files during inspection.
3. EDA utility imports completed successfully.
4. The notebook does not yet contain completed dataset-specific analysis.
5. No PCA figures or spectral visualizations were generated.
6. The reports/figures directory is empty.

### Conclusion

The notebook structure and EDA utilities are available, but dataset-specific EDA cannot proceed until the actual dataset files are accessible.

No synthetic or placeholder results are treated as scientific findings.
