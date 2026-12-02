

from pathlib import Path
import argparse

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# STEP 1: Configure input and output paths
project_folder = Path(__file__).resolve().parent

parser = argparse.ArgumentParser(
    description="Analyse synthetic resistance measurements"
)

parser.add_argument(
    "--input",
    type=Path,
    default=project_folder / "demo/data/synthetic_resistance.csv",
)

parser.add_argument(
    "--output-dir",
    type=Path,
    default=project_folder / "demo/results/resistance",
)

args = parser.parse_args()

input_path = args.input.resolve()
output_folder = args.output_dir.resolve()

if not input_path.is_file():
    raise FileNotFoundError(input_path)

output_folder.mkdir(parents=True, exist_ok=True)


# STEP 2: Load and validate data
data = pd.read_csv(input_path)

required = [
    "sample_id",
    "dopant",
    "resistance_status",
    "resistance_min_kohm",
    "resistance_max_kohm",
]

missing = [c for c in required if c not in data.columns]
if missing:
    raise ValueError(f"Missing columns: {missing}")

if data.empty or data["sample_id"].isna().any():
    raise ValueError("Sample identifiers must be present.")

if data["sample_id"].duplicated().any():
    raise ValueError("Duplicate sample identifiers detected.")

valid_statuses = {"Measured", "Above range"}

if not data["resistance_status"].isin(valid_statuses).all():
    raise ValueError("Unknown resistance status detected.")

measured_mask = data["resistance_status"].eq("Measured")
above_mask = data["resistance_status"].eq("Above range")

minimum = pd.to_numeric(
    data["resistance_min_kohm"], errors="raise"
)
maximum = pd.to_numeric(
    data["resistance_max_kohm"], errors="raise"
)

if minimum[measured_mask].isna().any() or maximum[measured_mask].isna().any():
    raise ValueError("Measured samples require both interval bounds.")

if not np.isfinite(minimum[measured_mask]).all() or not np.isfinite(maximum[measured_mask]).all():
    raise ValueError("Measured resistance values must be finite.")

if (minimum[measured_mask] <= 0).any():
    raise ValueError("Resistance must be positive for logarithmic plotting.")

if (maximum[measured_mask] < minimum[measured_mask]).any():
    raise ValueError("Invalid resistance interval.")

if minimum[above_mask].notna().any() or maximum[above_mask].notna().any():
    raise ValueError(
        "Above-range observations must not have numerical bounds."
    )


# STEP 3: Calculate a descriptive interval midpoint
# Geometric midpoint is appropriate for displaying
# a central position on logarithmic axes.
data["resistance_midpoint_kohm"] = np.nan

data.loc[measured_mask, "resistance_midpoint_kohm"] = np.sqrt(
    minimum[measured_mask] * maximum[measured_mask]
)

# STEP 4: Export validated results
table_path = output_folder / "synthetic_resistance_summary.csv"
data.to_csv(table_path, index=False)


# STEP 5: Create resistance comparison figure
fig, ax = plt.subplots(figsize=(10, 5.5))

measured_indices = np.flatnonzero(measured_mask.to_numpy())

for i in measured_indices:
    lower = minimum.iloc[i]
    upper = maximum.iloc[i]
    midpoint = data.iloc[i]["resistance_midpoint_kohm"]

    ax.vlines(i, lower, upper, color="royalblue", linewidth=3)
    ax.plot(i, midpoint, "o", color="royalblue", markersize=7)

for i in np.flatnonzero(above_mask.to_numpy()):
    ax.text(
        i, 0.93,
        "Above\nrange",
        transform=ax.get_xaxis_transform(),
        ha="center",
        va="top",
        fontsize=9,
        color="firebrick",
    )

ax.set_yscale("log")

ax.set_xticks(range(len(data)))
ax.set_xticklabels(
    data["sample_id"] + "\n" + data["dopant"],
    fontsize=9,
)

# Include all samples, including above-range observations
ax.set_xlim(-0.5, len(data) - 0.5)


ax.set_xlabel("Synthetic sample")
ax.set_ylabel("Resistance (kΩ, log scale)")
ax.set_title("Synthetic TiO₂ Resistance Comparison")
ax.grid(axis="y", alpha=0.3)
ax.margins(x=0.06)
fig.tight_layout()

figure_path = output_folder / "synthetic_resistance_comparison.png"
fig.savefig(figure_path, dpi=300, bbox_inches="tight")
plt.close(fig)


# STEP 6: Print summary
print("\nSynthetic resistance analysis completed.")
print(f"Total samples: {len(data)}")
print(f"Measured: {measured_mask.sum()}")
print(f"Above range: {above_mask.sum()}")
print(f"Saved table: {table_path}")
print(f"Saved figure: {figure_path}")
