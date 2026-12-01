# TerraSpectra - Final Presentation Speaking Notes

**Prepared:** 1 December 2026  
**Branch:** vridhi

---

## Slide 1 - Project Introduction

**Visual:** Project title, crop-field image and TerraSpectra workflow icon.

**Speaking notes:**

Good morning everyone. Our project is TerraSpectra - Hyperspectral Crop Disease Forecasting.

The objective is to develop a crop monitoring workflow that uses spectral data analysis, preprocessing, machine learning and geospatial visualization to support crop health assessment.

Our work covers data inspection, exploratory analysis, model development, backend integration and GIS visualization.

## Slide 2 - Problem Statement and Objectives

**Visual:** Crop monitoring challenge -> spectral data -> disease analysis -> visualization.

**Speaking notes:**

Crop disease monitoring requires reliable observations and a systematic way to analyze crop conditions.

Our proposed system aims to process spectral information, identify useful patterns, support crop condition classification and visualize prediction outputs geographically.

An important requirement is that predictions must be supported by verified datasets and model outputs.

## Slide 3 - Proposed Project Workflow

**Visual:** A horizontal workflow diagram:

Dataset Acquisition -> Data Quality -> Preprocessing -> EDA and PCA -> Model Training -> Evaluation -> API -> GIS Dashboard

**Speaking notes:**

The project follows a modular workflow.

First, the dataset and its metadata must be verified. Next, data quality checks and preprocessing are performed. EDA and PCA help explore the available spectral information.

The model pipeline is intended to perform classification. Its outputs can then be exposed through an API and visualized using a GIS dashboard.

## Slide 4 - EDA and Data Quality Work

**Visual:**
- EDA utility module
- Data quality checks
- Spectral band visualization concept
- PCA explained variance concept

**Speaking notes:**

My contribution focuses on exploratory data analysis and data quality utilities.

I implemented functions for input cube validation, data quality reporting, spectral band visualization, spectral signature plotting, normalization, PCA and classification evaluation.

I also prepared a notebook and automated tests.

The utilities are implemented, but actual dataset-specific spectral plots and PCA findings are pending because the approved raw dataset is not yet available in the inspected working branch.

## Slide 5 - Dataset and Model Pipeline

**Visual:** Two clearly separated dataset candidates and a model compatibility diagram.

**Speaking notes:**

The team reviewed two distinct dataset candidates.

The maize candidate is documented as six-channel multispectral image data. Separate wheat metadata describes durum wheat samples with VNIR and SWIR measurements.

These candidates cannot be treated as the same dataset.

The model audit also identified an input compatibility issue: the baseline CNN expects 200 input channels, whereas the documented maize candidate has six channels.

The dataset decision and model input configuration therefore require confirmation before valid training and evaluation.

## Slide 6 - Backend and GIS Dashboard

**Visual:** Backend -> API -> Frontend Dashboard -> Map.

**Speaking notes:**

The reviewed backend contains a FastAPI application with root and health-check endpoints.

The API contract documents an inference endpoint, but that endpoint was not present in the inspected implementation.

The React dashboard includes a backend health check and a GIS map. The currently inspected map uses demonstration polygons, not real model-generated disease predictions.

Live inference and verified map integration remain future work.

## Slide 7 - Implementation and Testing Evidence

**Visual:** Test result summary and module structure.

**Verified test evidence:**
- 23 tests passed
- 0 tests failed
- 3 Matplotlib non-interactive display warnings
- Test execution time: 4.55 seconds

**Speaking notes:**

The EDA and data QA software components were tested using the automated test suite.

All 23 tests passed, with no test failures. Three warnings were related to Matplotlib figure display under a non-interactive backend.

These tests establish software-level functionality under the tested conditions. They should not be interpreted as proof of real-world disease classification accuracy.

## Slide 8 - Limitations and Future Scope

**Visual:** Pending dataset -> verified analysis -> model evaluation -> live inference -> GIS integration.

**Speaking notes:**

The most important current limitation is that the final dataset has not been formally confirmed and the corresponding raw data is not available in the inspected working branch.

Therefore, final spectral analysis, PCA results, trained model metrics, disease prediction maps and acreage estimates cannot yet be reported.

The next steps are to approve the dataset, verify labels and wavelengths, complete data-specific analysis, resolve model compatibility, perform held-out evaluation and connect verified predictions to the GIS dashboard.

## Closing Statement

TerraSpectra has established a reusable software foundation and documented the integration requirements across the team.

The current work provides a starting point for a verified crop monitoring prototype. Further scientific conclusions and forecasting claims will require approved data, reproducible experiments and validated model outputs.

Thank you.

---

## Recommended Presentation Visuals

| Slide | Visual to prepare | Evidence status |
|---|---|---|
| 1 | Project title and crop monitoring image | Illustrative |
| 2 | Problem-to-solution diagram | Conceptual |
| 3 | End-to-end workflow diagram | Proposed workflow |
| 4 | EDA module and PCA workflow | Implemented utilities; no real dataset plots |
| 5 | Six-channel vs 200-channel compatibility diagram | Based on branch audits |
| 6 | Backend/API/GIS architecture | Inspected implementation |
| 7 | Automated testing summary | Verified test result |
| 8 | Limitations and future roadmap | Based on documented blockers |

**Presentation integrity:** Do not insert synthetic charts, unverified disease maps, invented accuracy values or unsupported acreage estimates as actual project results.
