
from pathlib import Path
import subprocess
import sys

import numpy as np
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_synthetic_resistance_workflow(tmp_path):
    """Verify the synthetic resistance analysis."""

    generator = PROJECT_ROOT / "demo/generate_synthetic_resistance.py"
    analyser = PROJECT_ROOT / "analyse_resistance_demo.py"
    input_file = PROJECT_ROOT / "demo/data/synthetic_resistance.csv"
    output_dir = tmp_path / "resistance"

    # Generate the reproducible synthetic dataset
    subprocess.run(
        [sys.executable, str(generator)],
        cwd=PROJECT_ROOT,
        check=True,
        capture_output=True,
        text=True,
    )

    assert input_file.is_file()

    # Run the analysis using a temporary output directory
    subprocess.run(
        [
            sys.executable,
            str(analyser),
            "--input",
            str(input_file),
            "--output-dir",
            str(output_dir),
        ],
        cwd=PROJECT_ROOT,
        check=True,
        capture_output=True,
        text=True,
    )

    # Check generated outputs
    table_path = output_dir / "synthetic_resistance_summary.csv"
    figure_path = output_dir / "synthetic_resistance_comparison.png"

    assert table_path.is_file()
    assert figure_path.is_file()
    assert figure_path.stat().st_size > 0

    # Check sample counts and measurement statuses
    results = pd.read_csv(table_path)

    assert len(results) == 8
    assert results["sample_id"].is_unique

    measured = results["resistance_status"].eq("Measured")
    above_range = results["resistance_status"].eq("Above range")

    assert measured.sum() == 6
    assert above_range.sum() == 2

    # Ensure measured intervals are valid
    assert (
        results.loc[measured, "resistance_min_kohm"] > 0
    ).all()

    assert (
        results.loc[measured, "resistance_max_kohm"]
        >= results.loc[measured, "resistance_min_kohm"]
    ).all()

    # Verify geometric midpoint calculations
    expected_midpoints = np.sqrt(
        results.loc[measured, "resistance_min_kohm"]
        * results.loc[measured, "resistance_max_kohm"]
    )

    np.testing.assert_allclose(
        results.loc[measured, "resistance_midpoint_kohm"],
        expected_midpoints,
    )

    # Above-range measurements must remain non-numerical
    assert results.loc[
        above_range, "resistance_midpoint_kohm"
    ].isna().all()

    assert results.loc[
        above_range, "resistance_min_kohm"
    ].isna().all()

    assert results.loc[
        above_range, "resistance_max_kohm"
    ].isna().all()
