# Shekhar Branch - Model Pipeline Audit

Audit date: 1 December 2026
Source branch: origin/sekhar
Audited by: Vridhi
Integration status: Reference audit only; no branch merge performed.

## 1. Files Reviewed

- configs/config.yaml
- src/dataset.py
- src/baseline.py
- src/model_3dcnn.py
- src/train.py
- src/train_3dcnn.py
- src/compare_models.py
- src/evaluate_3dcnn.py
- tests/test_model.py
- data/README.md
- requirements.txt

## 2. Model Architecture

### Baseline CNN
- Input channels: 200
- Number of classes: 2
- Uses 2D convolution layers.
- Expected input: (N, 200, Height, Width).

### 3D-CNN
- Uses Conv3d layers.
- Adds a channel dimension before model input.
- Expected input: (N, 1, Bands, Height, Width).
- Outputs two class scores by default.

## 3. Dataset Requirements

The dataset loader expects an NPZ file containing:
- cubes
- labels

Expected cube layout:
(N, Bands, Height, Width)

The loader checks dimensionality, matching sample counts, finite values and integer label dtype.

The data README describes provisional classes:
- 0 - Healthy
- 1 - Diseased

The README explicitly says actual class definitions must be confirmed.

## 4. Confirmed Code Issues

1. configs/config.yaml contains duplicate data keys.
   YAML parsing retains the later data mapping, which contains file and test_file but not file_path.
   The baseline training script accesses config["data"]["file_path"] and can therefore fail with KeyError.

2. The 3D-CNN training script saves:
   models/checkpoints/3dcnn_best.pth

   The evaluation script expects:
   models/checkpoints/3dcnn_model.pth

   The checkpoint filenames are inconsistent.

3. The baseline training script saves its checkpoint without first creating the parent directory.

4. The 3D-CNN evaluation script loads data/train_data.npz rather than a separate test dataset.

5. The model comparison script requires a test NPZ and both model checkpoints. These artifacts were not present in the audited branch inventory.

6. The model test uses random synthetic tensors. It checks forward pass, loss and backward pass, not real dataset performance.

7. The training and validation split uses random_split without stratification.

## 5. Dataset Compatibility Concern

The model configuration expects 200 input channels.

The separately audited Hepsiba maize candidate report describes six-channel image patches.

These inputs are not directly compatible with the baseline configuration. Dataset approval, spectral-band definitions and any conversion strategy must be confirmed before model integration.

The wheat metadata and maize candidate must remain separate until the project dataset is formally selected.

## 6. Verification Limitations

The branch inventory did not contain:
- data/train_data.npz
- data/test_data.npz
- trained model checkpoint files

Consequently, actual model training, checkpoint loading, test-set evaluation and model comparison were not independently reproduced.

No real-world accuracy, precision, recall or F1-score is claimed in this audit.

## 7. Recommended Actions

- Resolve the duplicate YAML data key.
- Standardize checkpoint filenames.
- Create checkpoint directories before saving.
- Use a separate held-out test dataset for final evaluation.
- Confirm the approved dataset and its actual band count.
- Validate label IDs and class definitions.
- Add tests for dataset loading and configuration consistency.
- Re-run training and evaluation only after compatible raw data is available.

## 8. Impact on Vridhi Work

The audit provides model input requirements and integration constraints for the EDA and final methodology documentation.

No Shekhar model code has been merged or copied into the Vridhi branch.
