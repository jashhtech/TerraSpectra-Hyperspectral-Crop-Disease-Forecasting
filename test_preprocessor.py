
import zipfile
import tempfile
from pathlib import Path
from io import BytesIO

import numpy as np
from PIL import Image

from src.dataset_preprocessor import load_image_mask_pair

zip_path = "data/raw/02_processed_patches.zip"

with zipfile.ZipFile(zip_path, "r") as archive:
    mask_names = [
        name for name in archive.namelist()
        if "/masks/" in name and name.endswith(".png")
    ]

    for mask_name in mask_names:
        mask_data = archive.read(mask_name)

        with Image.open(BytesIO(mask_data)) as img:
            sample_mask = np.array(img)

        if np.any(sample_mask):
            image_name = (
                mask_name.replace("/masks/", "/images/")
                .replace(".png", ".npy")
            )

            with tempfile.TemporaryDirectory() as temp_dir:
                image_path = Path(temp_dir) / "sample.npy"
                mask_path = Path(temp_dir) / "sample.png"

                image_path.write_bytes(archive.read(image_name))
                mask_path.write_bytes(mask_data)

                image, mask = load_image_mask_pair(
                    image_path, mask_path
                )

                print("NON-EMPTY MASK TEST PASSED")
                print("Image shape:", image.shape)
                print("Mask shape:", mask.shape)
                print("Mask classes:", np.unique(mask).tolist())
                break
    else:
        raise RuntimeError("No non-empty mask found")
