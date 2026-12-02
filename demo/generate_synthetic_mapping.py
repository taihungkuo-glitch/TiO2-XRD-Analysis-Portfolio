
from pathlib import Path

import pandas as pd


# STEP 1: Define output directory
output_folder = Path(__file__).resolve().parent / "data"
output_folder.mkdir(parents=True, exist_ok=True)


# STEP 2: Define illustrative sample relationships
# These mappings are entirely artificial.
# They do NOT describe original university samples.
mapping = pd.DataFrame({
    "sample_id": [
        "SYN-001",
        "SYN-003",
        "SYN-006",
    ],
    "xrd_sample_id": [
        "synthetic_tio2_A",
        "synthetic_tio2_B",
        "synthetic_tio2_C",
    ],
})


# STEP 3: Save mapping
output_path = output_folder / "synthetic_sample_mapping.csv"

mapping.to_csv(output_path, index=False)

print(f"Generated: {output_path}")
print(f"Number of artificial mappings: {len(mapping)}")
