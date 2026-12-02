
from pathlib import Path
import argparse

import numpy as np
import pandas as pd


# STEP 1: Configure paths
project_folder = Path(__file__).resolve().parent

parser = argparse.ArgumentParser(
    description="Integrate synthetic XRD and resistance data"
)

parser.add_argument(
    "--data-dir",
    type=Path,
    default=project_folder / "demo/data",
)

parser.add_argument(
    "--xrd-peaks-dir",
    type=Path,
    default=project_folder / "demo/results/peaks",
)

parser.add_argument(
    "--output-dir",
    type=Path,
    default=project_folder / "demo/results/integrated",
)


parser.add_argument(
    "--resistance-summary",
    type=Path,
    default=(
        project_folder
        / "demo/results/resistance/synthetic_resistance_summary.csv"
    ),
    help="Path to the validated resistance summary CSV",
)

args = parser.parse_args()

data_dir = args.data_dir.resolve()
peaks_dir = args.xrd_peaks_dir.resolve()
output_dir = args.output_dir.resolve()


# STEP 2: Read synthetic inputs
resistance = pd.read_csv(
    data_dir / "synthetic_resistance.csv"
)

mapping = pd.read_csv(
    data_dir / "synthetic_sample_mapping.csv"
)

if resistance.empty:
    raise ValueError("Resistance dataset is empty.")

if resistance["sample_id"].isna().any():
    raise ValueError("Missing resistance sample IDs.")

if resistance["sample_id"].duplicated().any():
    raise ValueError("Duplicate resistance sample IDs.")

if mapping.empty:
    raise ValueError("Synthetic mapping is empty.")

if mapping[["sample_id", "xrd_sample_id"]].isna().any().any():
    raise ValueError("Missing sample mapping identifiers.")

if mapping["sample_id"].duplicated().any():
    raise ValueError("Duplicate mapping sample IDs.")

if mapping["xrd_sample_id"].duplicated().any():
    raise ValueError("Duplicate XRD mapping IDs.")

unknown_samples = (
    set(mapping["sample_id"])
    - set(resistance["sample_id"])
)

if unknown_samples:
    raise ValueError(
        f"Mapping contains unknown samples: {sorted(unknown_samples)}"
    )

required_resistance = [
    "resistance_status",
    "resistance_midpoint_kohm",
]

# Use the validated resistance-analysis output rather
# than assuming a midpoint exists in the raw input.
resistance_summary = args.resistance_summary.resolve()

resistance = pd.read_csv(resistance_summary)

if resistance[required_resistance].isna().all().all():
    raise ValueError("Resistance summary is incomplete.")

if resistance["sample_id"].duplicated().any():
    raise ValueError("Duplicate resistance summary IDs.")


# STEP 3: Collect XRD peak features
xrd_features = []

for xrd_id in mapping["xrd_sample_id"]:

    peak_path = (
        peaks_dir / f"{xrd_id}_detected_peaks.csv"
    )

    if not peak_path.is_file():
        raise FileNotFoundError(
            f"Missing synthetic XRD peak table: {peak_path}"
        )

    peaks = pd.read_csv(peak_path)

    if not {"two_theta", "intensity"}.issubset(peaks.columns):
        raise ValueError(
            f"Missing XRD peak columns for {xrd_id}"
        )

    if peaks.empty:
        raise ValueError(
            f"No XRD peaks detected for {xrd_id}"
        )

    angles = pd.to_numeric(
        peaks["two_theta"], errors="raise"
    )

    intensities = pd.to_numeric(
        peaks["intensity"], errors="raise"
    )

    if not (
        np.isfinite(angles).all()
        and np.isfinite(intensities).all()
    ):
        raise ValueError("Non-finite XRD peak values.")

    xrd_features.append({
        "xrd_sample_id": xrd_id,
        "detected_peak_count": len(peaks),
        "strongest_peak_2theta": peaks.loc[
            intensities.idxmax(), "two_theta"
        ],
        "maximum_peak_intensity": intensities.max(),
    })

xrd_table = pd.DataFrame(xrd_features)


# STEP 4: Join the datasets
integrated = resistance.merge(
    mapping,
    on="sample_id",
    how="left",
    validate="one_to_one",
)

integrated = integrated.merge(
    xrd_table,
    on="xrd_sample_id",
    how="left",
    validate="many_to_one",
)

integrated["xrd_data_available"] = (
    integrated["xrd_sample_id"].notna()
)


# STEP 5: Validate integration results
if len(integrated) != len(resistance):
    raise ValueError("Sample count changed during integration.")

if integrated["sample_id"].duplicated().any():
    raise ValueError("Duplicate integrated sample IDs.")

has_xrd = integrated["xrd_data_available"]

if integrated.loc[
    has_xrd, "detected_peak_count"
].isna().any():
    raise ValueError(
        "Mapped XRD samples are missing peak features."
    )


# STEP 6: Export consolidated results
output_dir.mkdir(parents=True, exist_ok=True)

output_path = (
    output_dir / "synthetic_integrated_results.csv"
)

integrated.to_csv(output_path, index=False)


# STEP 7: Print summary
print("\nSynthetic integration completed successfully.")
print(f"Total samples: {len(integrated)}")
print(f"Samples with XRD features: {has_xrd.sum()}")
print(f"Samples without XRD features: {(~has_xrd).sum()}")

print("\nIntegrated data preview:")
print(
    integrated[
        [
            "sample_id",
            "dopant",
            "resistance_status",
            "resistance_midpoint_kohm",
            "xrd_sample_id",
            "detected_peak_count",
        ]
    ].to_string(index=False)
)

print(f"\nSaved: {output_path}")
