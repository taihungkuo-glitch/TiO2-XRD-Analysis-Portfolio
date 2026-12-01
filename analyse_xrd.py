
from pathlib import Path
import argparse

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from scipy.signal import find_peaks
from adjustText import adjust_text


# STEP 1: Define project paths
project_folder = Path(__file__).resolve().parent

# Default locations for private research analysis
default_input = project_folder / "data/processed"
default_output = project_folder / "results"



# STEP 2: Configure analysis settings
x_min = 10
x_max = 80

# Require stronger peaks relative to estimated noise
noise_multiplier = 8

# Reject narrow fluctuations
minimum_width = 5

# Maximum number of peak labels displayed
max_labels = 10



# STEP 3: Define the XRD analysis function
def analyse_xrd(file_path, figure_folder, peak_folder):

    print("\n" + "=" * 60)
    print(f"Analysing: {file_path.name}")
    print("=" * 60)

    # Import XRD data
    data = pd.read_csv(
        file_path,
        sep=r"\s+",
        skiprows=1,
        header=None,
        names=["two_theta", "intensity"],
    )

    if len(data) < 3:
        raise ValueError(
            "At least three measurements are required."
        )

    # Convert columns to numerical values
    for column in ["two_theta", "intensity"]:
        data[column] = pd.to_numeric(
            data[column],
            errors="raise",
        )

    # STEP 4: Validate the dataset
    if data.isna().any().any():
        raise ValueError(
            "Missing angle or intensity measurements."
        )

    if not np.isfinite(data.to_numpy()).all():
        raise ValueError(
            "Non-finite measurements detected."
        )

    angles = data["two_theta"].to_numpy()
    intensity = data["intensity"].to_numpy()

    if not np.all(np.diff(angles) > 0):
        raise ValueError(
            "Diffraction angles must be strictly increasing."
        )

    non_positive_count = int(
        np.sum(intensity <= 0)
    )

    print(f"Measurements: {len(data)}")
    print(
        f"2θ range: {angles.min():.2f}° "
        f"to {angles.max():.2f}°"
    )
    print(
        f"Non-positive intensity values: "
        f"{non_positive_count}"
    )



    # STEP 5: Estimate noise
    differences = np.diff(intensity)

    median_difference = np.median(differences)

    noise = (
        1.4826
        * np.median(
            np.abs(differences - median_difference)
        )
        / np.sqrt(2)
    )

    # Prevent a zero-noise detection threshold
    if noise <= 0:
        raise ValueError(
            "Noise estimate is zero; automatic peak "
            "detection requires review."
        )

    # Calculate the peak-detection threshold
    prominence_threshold = (
        noise_multiplier * noise
    )

    print(f"Estimated noise: {noise:.4f}")
    print(
        f"Prominence threshold: "
        f"{prominence_threshold:.4f}"
    )



    # STEP 6: Detect candidate peaks
    peaks, properties = find_peaks(
        intensity,
        prominence=prominence_threshold,
        width=minimum_width,
    )

    print(f"Detected peaks: {len(peaks)}")

    peak_table = pd.DataFrame({
        "two_theta": angles[peaks],
        "intensity": intensity[peaks],
        "prominence": properties["prominences"],
        "width_points": properties["widths"],
        "estimated_noise": noise,
        "prominence_threshold": prominence_threshold,
    })

    peak_path = (
        peak_folder
        / f"{file_path.stem}_detected_peaks.csv"
    )

    peak_table.to_csv(
        peak_path,
        index=False,
    )

    print(f"Saved peak table: {peak_path}")


    # STEP 7: Prepare logarithmic plotting
    # Non-positive intensities are represented as NaN,
    # preventing misleading connections across gaps.
    positive_mask = intensity > 0

    plot_intensity = np.where(
        positive_mask,
        intensity,
        np.nan,
    )

    visible_data = (
        (angles >= x_min)
        & (angles <= x_max)
        & positive_mask
    )

    displayed_labels = 0
    figure_status = "Not generated"

    if visible_data.any():

        # STEP 8: Create the figure
        fig, ax = plt.subplots(figsize=(10, 5))

        ax.plot(
            angles,
            plot_intensity,
            color="royalblue",
            linewidth=1,
        )

        ax.set_yscale("log")

        visible_peaks = [
            peak for peak in peaks
            if (
                x_min <= angles[peak] <= x_max
                and intensity[peak] > 0
            )
        ]

        ax.plot(
            angles[visible_peaks],
            intensity[visible_peaks],
            "rx",
            markersize=7,
        )


        # STEP 9: Format the graph
        ax.set_xlabel("2θ (degrees)")
        ax.set_ylabel(
            "Intensity (a.u., log scale)"
        )

        ax.set_title(
            f"XRD Pattern - {file_path.stem}",
            fontsize=10,
        )

        ax.set_xlim(x_min, x_max)

        # Major ticks every 10 degrees
        ax.set_xticks(range(10, 81, 10))

        # Minor ticks halfway between major ticks
        ax.set_xticks(
            range(15, 80, 10),
            minor=True,
        )

        ax.tick_params(
            axis="x",
            which="major",
            direction="in",
            length=8,
            width=1,
            top=False,
        )

        ax.tick_params(
            axis="x",
            which="minor",
            direction="in",
            length=4,
            width=1,
            top=False,
        )

        # Hide Y-axis ticks and labels
        ax.tick_params(
            axis="y",
            which="both",
            left=False,
            right=False,
            labelleft=False,
        )

        ax.grid(alpha=0.3)
        ax.margins(y=0.15)


        # STEP 10: Select the 10 most prominent peaks
        ranked_peaks = sorted(
            [
                (
                    peak,
                    properties["prominences"][j],
                )
                for j, peak in enumerate(peaks)
                if (
                    x_min <= angles[peak] <= x_max
                    and intensity[peak] > 0
                )
            ],
            key=lambda item: item[1],
            reverse=True,
        )

        label_peaks = [
            peak
            for peak, prominence
            in ranked_peaks[:max_labels]
        ]

        texts = []

        for peak in label_peaks:

            label = ax.text(
                angles[peak],
                intensity[peak],
                f"{angles[peak]:.2f}°",
                ha="center",
                va="bottom",
                fontsize=9,
            )

            texts.append(label)

        fig.tight_layout()

        # Automatically reduce label overlap
        if texts:
            adjust_text(
                texts,
                ax=ax,
                expand=(1.2, 1.5),
                ensure_inside_axes=True,
                iter_lim=50,
                arrowprops={
                    "arrowstyle": "-",
                    "color": "gray",
                    "lw": 0.5,
                },
            )

        displayed_labels = len(texts)


        # STEP 11: Save the figure
        figure_path = (
            figure_folder
            / f"{file_path.stem}_XRD.png"
        )

        fig.savefig(
            figure_path,
            dpi=300,
            bbox_inches="tight",
        )

        plt.close(fig)

        figure_status = "Generated"

        print(f"Saved figure: {figure_path}")

    else:
        print(
            "No positive intensities within "
            "the plotting range. Figure skipped."
        )


    # STEP 12: Return quality-control results
    return {
        "filename": file_path.name,
        "status": "Processed",
        "figure_status": figure_status,
        "number_of_measurements": len(data),
        "minimum_2theta": angles.min(),
        "maximum_2theta": angles.max(),
        "minimum_intensity": intensity.min(),
        "maximum_intensity": intensity.max(),
        "non_positive_intensity_count": non_positive_count,
        "estimated_noise": noise,
        "prominence_threshold": prominence_threshold,
        "number_of_detected_peaks": len(peaks),
        "number_of_displayed_labels": displayed_labels,
        "error": "",
    }


# STEP 13: Define the main batch-processing function
def main():

    # Accept input and output folders from the terminal
    parser = argparse.ArgumentParser(
        description="Batch XRD analysis and quality control"
    )

    parser.add_argument(
        "--input-dir",
        type=Path,
        default=default_input,
        help="Folder containing XRD .xy files",
    )

    parser.add_argument(
        "--output-dir",
        type=Path,
        default=default_output,
        help="Folder for generated figures and tables",
    )

    args = parser.parse_args()

    data_folder = args.input_dir.resolve()
    output_folder = args.output_dir.resolve()

    # STEP 14: Validate input and output paths
    if not data_folder.is_dir():
        raise FileNotFoundError(
            f"Input folder not found: {data_folder}"
        )

    if data_folder == output_folder:
        raise ValueError(
            "Input and output folders must be different."
        )

    xy_files = sorted(data_folder.glob("*.xy"))

    if not xy_files:
        raise FileNotFoundError(
            f"No .xy files found in: {data_folder}"
        )

    figure_folder = output_folder / "figures"
    peak_folder = output_folder / "peaks"
    table_folder = output_folder / "tables"

    figure_folder.mkdir(
        parents=True,
        exist_ok=True,
    )

    peak_folder.mkdir(
        parents=True,
        exist_ok=True,
    )

    table_folder.mkdir(
        parents=True,
        exist_ok=True,
    )

    print(f"\nInput folder: {data_folder}")
    print(f"Output folder: {output_folder}")
    print(f"Number of XRD files: {len(xy_files)}")

    quality_results = []


    # STEP 15: Process each selected XRD file
    for file_path in xy_files:

        try:
            result = analyse_xrd(
                file_path,
                figure_folder,
                peak_folder,
            )

        except (
            ValueError,
            TypeError,
            OSError,
            pd.errors.ParserError,
        ) as error:

            print(
                f"Unable to process "
                f"{file_path.name}: {error}"
            )

            result = {
                "filename": file_path.name,
                "status": "Failed",
                "figure_status": "Not generated",
                "error": str(error),
            }

        quality_results.append(result)


    # STEP 16: Export quality-control summary
    quality_table = pd.DataFrame(
        quality_results
    )

    summary_path = (
        table_folder
        / "XRD_data_quality_summary.csv"
    )

    quality_table.to_csv(
        summary_path,
        index=False,
    )

    print("\nXRD data-quality summary:")
    print(
        quality_table.to_string(index=False)
    )

    successful = (
        quality_table["status"] == "Processed"
    ).sum()

    failed = (
        quality_table["status"] == "Failed"
    ).sum()

    print("\n" + "=" * 60)
    print("XRD batch analysis finished.")
    print(f"Successfully processed: {successful}")
    print(f"Failed: {failed}")
    print(f"Saved summary: {summary_path}")
    print("=" * 60)


# STEP 17: Run the script
if __name__ == "__main__":
    main()
