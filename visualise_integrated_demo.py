
from pathlib import Path
import argparse

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch


# STEP 1: Configure file paths
project_folder = Path(__file__).resolve().parent

parser = argparse.ArgumentParser(
    description="Visualise synthetic materials data availability"
)

parser.add_argument(
    "--input",
    type=Path,
    default=(
        project_folder
        / "demo/results/integrated/synthetic_integrated_results.csv"
    ),
)

parser.add_argument(
    "--output-dir",
    type=Path,
    default=project_folder / "demo/results/integrated",
)

args = parser.parse_args()

input_path = args.input.resolve()
output_folder = args.output_dir.resolve()

if not input_path.is_file():
    raise FileNotFoundError(
        f"Integrated dataset not found: {input_path}"
    )


# STEP 2: Load and validate data
data = pd.read_csv(input_path)

required_columns = [
    "sample_id",
    "resistance_status",
    "resistance_midpoint_kohm",
    "xrd_sample_id",
    "xrd_data_available",
    "detected_peak_count",
]

missing = [
    column for column in required_columns
    if column not in data.columns
]

if missing:
    raise ValueError(f"Missing required columns: {missing}")

if data.empty:
    raise ValueError("Integrated dataset is empty.")

if data["sample_id"].isna().any():
    raise ValueError("Missing sample identifiers.")

if data["sample_id"].duplicated().any():
    raise ValueError("Duplicate sample identifiers.")

valid_statuses = {"Measured", "Above range"}

if not data["resistance_status"].isin(valid_statuses).all():
    raise ValueError("Unexpected resistance status.")

# Convert and validate the availability column
availability = data["xrd_data_available"]

if not availability.isin([True, False]).all():
    raise ValueError("XRD availability must be boolean.")

measured = data["resistance_status"].eq("Measured")
above_range = data["resistance_status"].eq("Above range")

midpoints = pd.to_numeric(
    data["resistance_midpoint_kohm"],
    errors="raise",
)

if (
    midpoints[measured].isna().any()
    or not np.isfinite(midpoints[measured]).all()
    or (midpoints[measured] <= 0).any()
):
    raise ValueError("Invalid measured resistance midpoint.")

if midpoints[above_range].notna().any():
    raise ValueError(
        "Above-range samples must not have resistance midpoints."
    )

if data.loc[availability, "xrd_sample_id"].isna().any():
    raise ValueError("Available XRD data requires a sample mapping.")

if data.loc[~availability, "xrd_sample_id"].notna().any():
    raise ValueError("Unexpected XRD sample mapping.")

if data.loc[availability, "detected_peak_count"].isna().any():
    raise ValueError("Mapped samples require XRD peak features.")

if data.loc[~availability, "detected_peak_count"].notna().any():
    raise ValueError("Unmapped samples have unexpected XRD features.")


# STEP 3: Define availability categories
# 0 = Missing / unavailable
# 1 = Measured / available
# 2 = Above instrument range

matrix = np.zeros((len(data), 2), dtype=int)

matrix[:, 0] = np.where(
    measured, 1, 2
)

matrix[:, 1] = np.where(
    availability, 1, 0
)


# STEP 4: Configure category colours
cmap = ListedColormap([
    "#A7ACB3",  # Missing
    "#32967D",  # Available
    "#D9A044",  # Above range
])


# STEP 5: Create figure
fig_height = max(4.5, len(data) * 0.55 + 1.5)

fig, ax = plt.subplots(
    figsize=(8.5, fig_height)
)

ax.imshow(
    matrix,
    cmap=cmap,
    vmin=-0.5,
    vmax=2.5,
    aspect="auto",
    interpolation="nearest",
)


# STEP 6: Add row and column labels
ax.set_xticks([0, 1])
ax.set_xticklabels(
    ["Electrical resistance", "XRD peak features"],
    fontsize=11,
)

ax.set_yticks(np.arange(len(data)))
ax.set_yticklabels(
    data["sample_id"],
    fontsize=10,
)

ax.xaxis.tick_top()
ax.tick_params(
    axis="both",
    which="both",
    length=0,
    pad=10,
)


# STEP 7: Add text inside each cell
category_labels = {
    0: "Not available",
    1: "Available",
    2: "Above range",
}

for row_index in range(len(data)):
    for column_index in range(2):

        category = matrix[row_index, column_index]

        ax.text(
            column_index,
            row_index,
            category_labels[category],
            ha="center",
            va="center",
            fontsize=10,
            color=(
                "white" if category == 1
                else "#252525"
            ),
            weight="medium",
        )


# STEP 8: Add separators between cells
ax.set_xticks(
    np.arange(-0.5, 2, 1),
    minor=True,
)

ax.set_yticks(
    np.arange(-0.5, len(data), 1),
    minor=True,
)

ax.grid(
    which="minor",
    color="white",
    linewidth=3,
)

ax.tick_params(
    which="minor",
    bottom=False,
    left=False,
)


# STEP 9: Add title and legend
ax.set_title(
    "Synthetic Materials Data Availability",
    fontsize=14,
    weight="bold",
    pad=48,
)

legend_items = [
    Patch(facecolor="#32967D", label="Measured / Available"),
    Patch(facecolor="#D9A044", label="Above instrument range"),
    Patch(facecolor="#A7ACB3", label="Not available"),
]

ax.legend(
    handles=legend_items,
    loc="upper center",
    bbox_to_anchor=(0.5, -0.07),
    ncol=3,
    frameon=False,
    fontsize=9,
)

fig.tight_layout()


# STEP 10: Save figure
output_folder.mkdir(
    parents=True,
    exist_ok=True,
)

figure_path = (
    output_folder
    / "synthetic_data_availability.png"
)

fig.savefig(
    figure_path,
    dpi=300,
    bbox_inches="tight",
)

plt.close(fig)


# STEP 11: Print summary
print("\nIntegrated visualisation completed.")
print(f"Total samples: {len(data)}")
print(f"Measured resistance: {measured.sum()}")
print(f"Above-range resistance: {above_range.sum()}")
print(f"XRD features available: {availability.sum()}")
print(f"XRD features missing: {(~availability).sum()}")
print(f"Saved figure: {figure_path}")
