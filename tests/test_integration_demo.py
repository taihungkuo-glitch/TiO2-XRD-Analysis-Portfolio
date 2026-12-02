
from pathlib import Path
import subprocess
import sys

import numpy as np
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def run_script(script, *arguments):
    """Run a project script and fail if it raises an error."""
    return subprocess.run(
        [
            sys.executable,
            str(PROJECT_ROOT / script),
            *map(str, arguments),
        ],
        cwd=PROJECT_ROOT,
        check=True,
        capture_output=True,
        text=True,
    )


def test_synthetic_data_integration(tmp_path):
    """Check XRD/resistance joins and missing-data handling."""

    # STEP 1: Generate entirely synthetic input data
    run_script("demo/generate_synthetic_xrd.py")
    run_script("demo/generate_synthetic_resistance.py")
    run_script("demo/generate_synthetic_mapping.py")

    # STEP 2: Produce the input analysis summaries
    # The integration script currently reads resistance
    # results from demo/results/resistance/.
    run_script("analyse_resistance_demo.py")

    run_script(
        "analyse_xrd.py",
        "--input-dir", PROJECT_ROOT / "demo/data",
        "--output-dir", PROJECT_ROOT / "demo/results",
    )

    # STEP 3: Integrate the synthetic analyses
    output_dir = tmp_path / "integrated"

    run_script(
        "integrate_synthetic_results.py",
        "--output-dir", output_dir,
    )

    output_file = (
        output_dir / "synthetic_integrated_results.csv"
    )

    assert output_file.is_file()


    # STEP 8: Generate the integrated data-availability figure
    figure_output_dir = tmp_path / "figures"

    run_script(
        "visualise_integrated_demo.py",
        "--input", output_file,
        "--output-dir", figure_output_dir,
    )

    figure_path = (
        figure_output_dir
        / "synthetic_data_availability.png"
    )

    # Verify that the figure was generated
    assert figure_path.is_file()
    assert figure_path.stat().st_size > 0

    # STEP 4: Read and validate integrated results
    data = pd.read_csv(output_file)

    assert len(data) == 8
    assert data["sample_id"].is_unique

    required_columns = {
        "sample_id",
        "dopant",
        "resistance_status",
        "resistance_midpoint_kohm",
        "xrd_sample_id",
        "detected_peak_count",
        "strongest_peak_2theta",
        "xrd_data_available",
    }

    assert required_columns.issubset(data.columns)

    # STEP 5: Verify sample mapping
    expected_mapping = {
        "SYN-001": "synthetic_tio2_A",
        "SYN-003": "synthetic_tio2_B",
        "SYN-006": "synthetic_tio2_C",
    }

    mapped = data.loc[data["xrd_data_available"]]

    assert len(mapped) == 3
    assert len(data) - len(mapped) == 5

    actual_mapping = dict(
        zip(mapped["sample_id"], mapped["xrd_sample_id"])
    )

    assert actual_mapping == expected_mapping

    # STEP 6: Check XRD features are present only
    # for samples with artificial mapping records
    assert mapped["detected_peak_count"].notna().all()
    assert (mapped["detected_peak_count"] > 0).all()

    assert mapped["strongest_peak_2theta"].notna().all()

    unmapped = data.loc[~data["xrd_data_available"]]

    assert unmapped["xrd_sample_id"].isna().all()
    assert unmapped["detected_peak_count"].isna().all()
    assert unmapped["strongest_peak_2theta"].isna().all()

    # STEP 7: Check resistance status handling
    measured = data["resistance_status"].eq("Measured")
    above_range = data["resistance_status"].eq("Above range")

    assert measured.sum() == 6
    assert above_range.sum() == 2

    assert np.isfinite(
        data.loc[measured, "resistance_midpoint_kohm"]
    ).all()

    assert data.loc[
        above_range, "resistance_midpoint_kohm"
    ].isna().all()

    print("\nSynthetic integration validation passed.")
