
from pathlib import Path

import numpy as np
import pandas as pd


# STEP 1: Define the output folder
# Synthetic data will be saved inside demo/data/
output_folder = Path(__file__).resolve().parent / "data"

output_folder.mkdir(
    parents=True,
    exist_ok=True,
)


# STEP 2: Create diffraction angles
# From 10 to 80 degrees, with 0.02-degree steps
two_theta = np.arange(10.0, 80.01, 0.02)


# STEP 3: Define a Gaussian peak
def gaussian_peak(x, centre, height, width):
    return height * np.exp(
        -0.5 * ((x - centre) / width) ** 2
    )


# STEP 4: Set a reproducible random seed
rng = np.random.default_rng(42)


# STEP 5: Define synthetic XRD samples
# These are entirely artificial measurements.
synthetic_samples = {
    "synthetic_tio2_A": [
        (25.3, 150, 0.20),
        (37.8, 65, 0.25),
        (48.0, 100, 0.23),
        (53.9, 45, 0.25),
        (55.1, 35, 0.25),
    ],
    "synthetic_tio2_B": [
        (25.4, 130, 0.22),
        (37.9, 80, 0.24),
        (48.1, 90, 0.25),
        (53.8, 55, 0.25),
        (55.2, 40, 0.25),
    ],
    "synthetic_tio2_C": [
        (25.2, 170, 0.18),
        (37.7, 70, 0.25),
        (47.9, 110, 0.22),
        (54.0, 50, 0.26),
        (55.0, 40, 0.24),
    ],
}


# STEP 6: Generate each synthetic pattern
for sample_name, peaks in synthetic_samples.items():

    # Start with a positive baseline
    intensity = np.full_like(two_theta, 5.0)

    # Add artificial diffraction peaks
    for centre, height, width in peaks:
        intensity += gaussian_peak(
            two_theta,
            centre,
            height,
            width,
        )

    # Add reproducible random noise
    intensity += rng.normal(
        loc=0.0,
        scale=0.8,
        size=len(two_theta),
    )

    # Ensure all values are positive
    intensity = np.maximum(intensity, 0.01)

    # Create a two-column DataFrame
    data = pd.DataFrame({
        "two_theta": two_theta,
        "intensity": intensity,
    })

    # Save the data as an XY file
    output_path = output_folder / f"{sample_name}.xy"

    data.to_csv(
        output_path,
        sep=" ",
        index=False,
        float_format="%.6f",
    )

    print(
        f"Generated: {output_path.name} "
        f"({len(data)} measurements)"
    )


print("\nSynthetic XRD dataset generated successfully.")
