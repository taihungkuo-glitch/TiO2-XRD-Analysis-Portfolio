

from pathlib import Path
import subprocess
import sys

import numpy as np
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Known synthetic peak positions, defined in the
# synthetic XRD generator. These are NOT experimental.
EXPECTED_PEAKS = {
    "synthetic_tio2_A": [25.3, 37.8, 48.0, 53.9, 55.1],
    "synthetic_tio2_B": [25.4, 37.9, 48.1, 53.8, 55.2],
    "synthetic_tio2_C": [25.2, 37.7, 47.9, 54.0, 55.0],
}

POSITION_TOLERANCE = 0.10


def test_synthetic_peak_detection_accuracy(tmp_path):
    """Evaluate peak detection against known synthetic peaks."""

    # STEP 1: Generate reproducible synthetic data
    subprocess.run(
        [
            sys.executable,
            str(PROJECT_ROOT / "demo/generate_synthetic_xrd.py"),
        ],
        cwd=PROJECT_ROOT,
        check=True,
        capture_output=True,
        text=True,
    )

    # STEP 2: Run XRD peak detection
    output_dir = tmp_path / "xrd_accuracy"

    subprocess.run(
        [
            sys.executable,
            str(PROJECT_ROOT / "analyse_xrd.py"),
            "--input-dir",
            str(PROJECT_ROOT / "demo/data"),
            "--output-dir",
            str(output_dir),
        ],
        cwd=PROJECT_ROOT,
        check=True,
        capture_output=True,
        text=True,
    )

    # STEP 3: Evaluate detection performance
    total_expected = 0
    total_detected = 0
    total_matched = 0
    position_errors = []

    for sample, expected_positions in EXPECTED_PEAKS.items():

        peak_file = (
            output_dir
            / "peaks"
            / f"{sample}_detected_peaks.csv"
        )

        assert peak_file.is_file()

        detected = pd.read_csv(peak_file)
        detected_positions = detected["two_theta"].to_numpy()

        expected_positions = np.asarray(
            expected_positions, dtype=float
        )

        total_expected += len(expected_positions)
        total_detected += len(detected_positions)

        # Match each detected peak to at most one expected
        # peak, using the nearest valid pair first.
        candidates = []

        for i, expected in enumerate(expected_positions):
            for j, observed in enumerate(detected_positions):
                error = abs(observed - expected)

                if error <= POSITION_TOLERANCE:
                    candidates.append((error, i, j))

        matched_expected = set()
        matched_detected = set()

        for error, i, j in sorted(candidates):
            if i in matched_expected or j in matched_detected:
                continue

            matched_expected.add(i)
            matched_detected.add(j)

            position_errors.append(error)
            total_matched += 1

        assert len(matched_expected) == len(expected_positions), (
            f"{sample}: some expected peaks were not detected"
        )

        assert len(matched_detected) == len(detected_positions), (
            f"{sample}: unexpected additional peaks detected"
        )

    # STEP 4: Calculate quantitative metrics
    precision = total_matched / total_detected
    recall = total_matched / total_expected

    mean_absolute_error = float(np.mean(position_errors))
    maximum_error = float(np.max(position_errors))

    # STEP 5: Validate performance
    assert total_expected == 15
    assert total_matched == 15
    assert total_detected == 15

    assert precision == 1.0
    assert recall == 1.0
    assert maximum_error <= POSITION_TOLERANCE

    print("\nSynthetic XRD peak-validation results:")
    print(f"Expected peaks: {total_expected}")
    print(f"Detected peaks: {total_detected}")
    print(f"Matched peaks: {total_matched}")
    print(f"Precision: {precision:.1%}")
    print(f"Recall: {recall:.1%}")
    print(f"Mean absolute error: {mean_absolute_error:.4f}°")
    print(f"Maximum position error: {maximum_error:.4f}°")
