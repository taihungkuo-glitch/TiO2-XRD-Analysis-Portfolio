
from pathlib import Path
import subprocess
import sys
import tempfile

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
GENERATOR = PROJECT_ROOT / "demo/generate_synthetic_xrd.py"
ANALYSER = PROJECT_ROOT / "analyse_xrd.py"


def test_synthetic_xrd_workflow():

    # Use temporary folders to avoid modifying
    # private research files or existing demo results.
    with tempfile.TemporaryDirectory() as temp_dir:

        temp_path = Path(temp_dir)
        demo_input = temp_path / "data"
        demo_output = temp_path / "results"

        # The generator writes to demo/data, so run it
        # only if the three synthetic datasets are absent.
        synthetic_files = sorted(
            (PROJECT_ROOT / "demo/data").glob("synthetic_tio2_*.xy")
        )

        assert len(synthetic_files) == 3, (
            "Generate the synthetic datasets first."
        )

        subprocess.run(
            [
                sys.executable,
                str(ANALYSER),
                "--input-dir",
                str(PROJECT_ROOT / "demo/data"),
                "--output-dir",
                str(demo_output),
            ],
            cwd=PROJECT_ROOT,
            check=True,
        )

        summary_file = (
            demo_output / "tables/XRD_data_quality_summary.csv"
        )

        assert summary_file.is_file()

        summary = pd.read_csv(summary_file)

        assert len(summary) == 3
        assert (summary["status"] == "Processed").all()

        figures = list(
            (demo_output / "figures").glob("*.png")
        )

        peak_tables = list(
            (demo_output / "peaks").glob("*_detected_peaks.csv")
        )

        assert len(figures) == 3
        assert len(peak_tables) == 3
