# Hepsiba Branch Dataset and Code Audit

Date: 1 December 2026

## 1. Dataset Evidence

The Hepsiba branch reports a UAV Multispectral Maize dataset.

- Images: 1,792
- Masks: 1,792
- Matched pairs: 1,792
- Image dimensions: 224 x 224 x 6
- Mask dimensions: 224 x 224
- Empty masks: 96
- Mask class IDs: 0, 1, 2, 3, 4
- Reported validation errors: 0

These values are taken from the branch-generated dataset summary and validation report. The raw archive was not available in the inspected branch tree, so the results could not be independently reproduced.

## 2. Code Review

### dataset_validator.py
- Reads data/raw/02_processed_patches.zip.
- Identifies NPY images and PNG masks.
- Matches files using their base filenames.
- Checks image shape against (224, 224, 6).
- Checks mask shape against (224, 224).
- Counts empty masks and observed mask values.
- Does not explicitly validate mask IDs against an allowed class list.

### dataset_summary.py
- Generates aggregate image, mask, pairing and shape counts.
- Counts mask pixels for each observed class ID.
- Counts empty masks.
- Writes results/dataset_summary.json.

### dataset_preprocessor.py
- Loads NPY images and PNG masks.
- Checks image dimensionality and six-channel structure.
- Checks numeric and finite image values.
- Checks image-mask dimensional compatibility.
- Converts image layout from HWC to CHW.
- Preserves mask labels without modification.

## 3. Physical Data Availability

The inspected Hepsiba branch contains:
- data/metadata/Data_description.csv
- data/metadata/VNIR_data.csv
- data/metadata/SWIR_data.csv
- data/samples/test_sample.hdr

The inspected branch does not contain the referenced raw ZIP archive or tracked NPY image and PNG mask files.

The ENVI header describes 64 samples, 64 lines, 6 bands, data type 4 and BSQ interleave. A corresponding binary data file was not found.

## 4. Separate Dataset Candidates

The wheat metadata describes durum wheat genotypes EPO_67 and EPO_68, infection status, and VNIR/SWIR acquisition records.

The maize candidate describes UAV multispectral image patches and segmentation masks.

These are separate dataset candidates and must not be combined without documented confirmation.

## 5. Pending Verification

- Obtain the actual maize image-mask ZIP archive.
- Re-run validation independently.
- Confirm the meaning of mask IDs 0 to 4.
- Confirm the meaning and usability of the sixth Alpha channel.
- Obtain the matching ENVI binary file if wheat spectral analysis is required.
- Confirm which dataset is the approved project dataset.

## 6. Impact on Vridhi EDA

The existing EDA utilities and tests are available, but actual dataset-specific spectral analysis and PCA remain blocked until compatible raw data is available.

No disease prediction accuracy, PCA findings, spectral plots or scientific conclusions are claimed from the aggregate metadata alone.
