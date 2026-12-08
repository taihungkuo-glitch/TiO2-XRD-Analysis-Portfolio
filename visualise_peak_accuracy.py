
from pathlib import Path
import argparse

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent

# Ground-truth positions from the synthetic XRD examples.
# These are artificial reference positions, not experimental data.
EXPECTED_PEAKS = {
    "synthetic_tio2_A": [25.3, 37.8, 48.0, 53.9, 55.1],
    "synthetic_tio2_B": [25.4, 37.9, 48.1, 53.8, 55.2],
    "synthetic_tio2_C": [25.2, 37.7, 47.9, 54.0, 55.0],
}

TOLERANCE = 0.10


def match_peaks(expected, detected, tolerance):
    """Match expected and detected peaks one-to-one."""
    candidates = []

    for i, reference in enumerate(expected):
        for j, observed in enumerate(detected):
            error = abs(observed - reference)

            if error <= tolerance:
                candidates.append((error, i, j))

    matched_expected = set()
    matched_detected = set()
    matches = []

    # Assign the closest available pairs first.
    for error, i, j in sorted(candidates):
        if i in matched_expected or j in matched_detected:
            continue

        matched_expected.add(i)
        matched_detected.add(j)
        matches.append((expected[i], detected[j]))

    return matches


def main():
    parser = argparse.ArgumentParser(
        description="Visualise synthetic XRD peak-detection accuracy."
    )

    parser.add_argument(
        "--peaks-dir",
        type=Path,
        default=PROJECT_ROOT / "demo/results/peaks",
    )

    parser.add_argument(
        "--output",
        type=Path,
        default=PROJECT_ROOT
        / "demo/assets/synthetic_peak_accuracy.png",
    )

    args = parser.parse_args()

    records = []
    total_expected = 0
    total_detected = 0
    markers = ["o", "s", "^"]

    fig, ax = plt.subplots(figsize=(10, 6))

    for index, (sample, expected_list) in enumerate(
        EXPECTED_PEAKS.items()
    ):
        peak_file = (
            args.peaks_dir
            / f"{sample}_detected_peaks.csv"
        )

        if not peak_file.exists():
            raise FileNotFoundError(
                f"Missing peak table: {peak_file}\n"
                "Run analyse_xrd.py first."
            )

        df = pd.read_csv(peak_file)

        if "two_theta" not in df.columns:
            raise ValueError(
                f"Missing two_theta column in {peak_file}"
            )

        detected = df["two_theta"].to_numpy(dtype=float)
        expected = np.array(expected_list, dtype=float)

        if not np.isfinite(detected).all():
            raise ValueError(
                f"Non-finite detected positions in {peak_file}"
            )

        total_expected += len(expected)
        total_detected += len(detected)

        matches = match_peaks(
            expected,
            detected,
            TOLERANCE,
        )

        for reference, observed in matches:
            records.append(
                {
                    "sample": sample,
                    "expected": reference,
                    "detected": observed,
                    "signed_error": observed - reference,
                    "absolute_error": abs(observed - reference),
                }
            )

        if matches:
            reference_positions = [
                reference for reference, _ in matches
            ]

            signed_errors = [
                observed - reference
                for reference, observed in matches
            ]

            ax.scatter(
                reference_positions,
                signed_errors,
                marker=markers[index],
                s=75,
                label=sample.replace("synthetic_tio2_", "Sample "),
                zorder=3,
            )

    if not records:
        raise ValueError(
            "No matched peaks found within the tolerance."
        )

    results = pd.DataFrame(records)

    matched_count = len(results)

    precision = matched_count / total_detected
    recall = matched_count / total_expected

    mae = results["absolute_error"].mean()
    max_error = results["absolute_error"].max()

    # Reference line and matching-tolerance boundaries.
    ax.axhline(
        0,
        color="black",
        linestyle="-",
        linewidth=1,
        label="Zero error",
    )

    ax.axhline(
        TOLERANCE,
        color="grey",
        linestyle="--",
        linewidth=1,
    )

    ax.axhline(
        -TOLERANCE,
        color="grey",
        linestyle="--",
        linewidth=1,
        label="Matching tolerance",
    )

    ax.set_title(
        "Synthetic XRD Peak-Detection Accuracy",
        fontsize=15,
        fontweight="bold",
        pad=14,
    )

    ax.set_xlabel("Expected peak position, 2θ (°)")
    ax.set_ylabel("Detected − expected position (°)")

    ax.set_ylim(-0.12, 0.12)
    ax.grid(alpha=0.25)
    ax.legend(loc="upper right")

    summary = (
        f"Matched peaks: {matched_count}/{total_expected}\n"
        f"Precision: {precision:.1%}\n"
        f"Recall: {recall:.1%}\n"
        f"Mean absolute error: {mae:.4f}°\n"
        f"Maximum absolute error: {max_error:.4f}°"
    )

    ax.text(
        0.02,
        0.03,
        summary,
        transform=ax.transAxes,
        fontsize=9,
        verticalalignment="bottom",
        bbox={
            "boxstyle": "round,pad=0.5",
            "facecolor": "white",
            "alpha": 0.9,
        },
    )

    fig.text(
        0.5,
        0.015,
        "Artificial reference positions only; "
        "not a validation of experimental XRD accuracy.",
        ha="center",
        fontsize=9,
        color="grey",
    )

    fig.tight_layout(rect=(0, 0.04, 1, 1))

    args.output.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    fig.savefig(
        args.output,
        dpi=200,
        bbox_inches="tight",
    )

    plt.close(fig)

    print("\nSynthetic peak-detection accuracy")
    print("---------------------------------")
    print(f"Expected peaks: {total_expected}")
    print(f"Detected peaks: {total_detected}")
    print(f"Matched peaks: {matched_count}")
    print(f"Precision: {precision:.2%}")
    print(f"Recall: {recall:.2%}")
    print(f"Mean absolute error: {mae:.5f}°")
    print(f"Maximum absolute error: {max_error:.5f}°")
    print(f"\nFigure saved to: {args.output}")

    if matched_count != total_expected:
        print(
            "Warning: Some expected peaks were not matched."
        )

    if matched_count != total_detected:
        print(
            "Warning: Some detected peaks were not matched."
        )


if __name__ == "__main__":
    main()
