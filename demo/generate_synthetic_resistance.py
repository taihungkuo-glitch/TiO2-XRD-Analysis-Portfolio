
from pathlib import Path

import numpy as np
import pandas as pd


# STEP 1: Define output location
output_folder = Path(__file__).resolve().parent / "data"
output_folder.mkdir(parents=True, exist_ok=True)


# STEP 2: Create entirely synthetic sample data
# These values are illustrative, not experimental measurements.
samples = [
    ("SYN-001", "Undoped", "Measured", 140.0, 160.0),
    ("SYN-002", "Ta", "Measured", 25.0, 30.0),
    ("SYN-003", "Ta", "Measured", 4.0, 5.0),
    ("SYN-004", "Nb", "Measured", 7.0, 9.0),
    ("SYN-005", "Mo", "Measured", 35.0, 42.0),
    ("SYN-006", "Mo", "Measured", 3.0, 4.0),
    ("SYN-007", "V", "Above range", np.nan, np.nan),
    ("SYN-008", "W", "Above range", np.nan, np.nan),
]

data = pd.DataFrame(
    samples,
    columns=[
        "sample_id",
        "dopant",
        "resistance_status",
        "resistance_min_kohm",
        "resistance_max_kohm",
    ],
)

output_path = output_folder / "synthetic_resistance.csv"

data.to_csv(output_path, index=False)

print(f"Generated: {output_path}")
print(f"Number of synthetic samples: {len(data)}")
