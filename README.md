# TiO₂ XRD Analysis | Python Portfolio

**Automated Peak Detection · Data Validation · Scientific Visualisation · Reproducible Analysis**

A Python-based scientific data-analysis project demonstrating automated X-ray diffraction (XRD) processing and quality control using reproducible synthetic TiO₂ diffraction patterns.

The project was developed from my experience in materials chemistry research and demonstrates transferable skills in **Python programming, data processing, numerical analysis, automation and technical reporting**.

## Example Output

![Synthetic TiO2 XRD pattern with automatically detected peaks](demo/assets/synthetic_tio2_A_XRD.png)

*Example of a fully synthetic diffraction pattern processed using the automated peak-detection workflow. All plotted measurements are artificial.*

## Electrical Resistance Analysis

This additional workflow demonstrates automated validation, analysis and visualisation of synthetic electrical resistance measurements for TiO₂ thin films.

The demonstration includes six measured resistance intervals and two observations marked as exceeding the instrument's measurement range.

## Integrated Materials Data Analysis

This workflow demonstrates how to combine outputs from different scientific analyses using Pandas, while preserving data quality and handling incomplete records.

It integrates synthetic XRD peak information with synthetic electrical resistance measurements through an explicitly defined sample-mapping table.

All sample relationships are artificial and do not represent actual experimental measurements.

### Integrated Data Quality Visualisation

![Synthetic materials data availability](demo/assets/synthetic_data_availability.png)

*Data-availability matrix for eight artificial TiO₂ samples. Green indicates available measurements, orange indicates resistance above the instrument's measurement range, and grey indicates unavailable XRD features.*

The visualisation highlights differences between missing information and measurements that exceed instrument limits. Three synthetic samples have both resistance measurements and mapped XRD features, while five have no mapped XRD information.

This enables assessment of data completeness before conducting further structural–electrical comparisons.

Run the visualisation using:

```bash
python visualise_integrated_demo.py
```

The generated figure is saved to `demo/results/integrated/synthetic_data_availability.png`.

### Key Features

- **Data integration:** Combine resistance measurements and XRD peak features using Pandas joins.
- **Sample matching:** Use an explicit mapping table rather than assuming datasets share sample identifiers.
- **Data validation:** Check duplicate identifiers, missing mapping values and inconsistent records.
- **Missing-data handling:** Preserve samples without XRD measurements instead of inventing values.
- **Analytical reporting:** Generate a consolidated CSV containing electrical and structural features.
- **Automated testing:** Verify sample counts, mapping accuracy, resistance statuses and missing values.

### Run the Integration

First, generate the synthetic inputs and analysis outputs:

```bash
python demo/generate_synthetic_xrd.py
python demo/generate_synthetic_resistance.py
python demo/generate_synthetic_mapping.py

python analyse_xrd.py --input-dir demo/data --output-dir demo/results
python analyse_resistance_demo.py
```

Then run the integration:

```bash
python integrate_synthetic_results.py
```

The resulting dataset is saved to:

`demo/results/integrated/synthetic_integrated_results.csv`

### Expected Results

| Metric | Expected |
|---|---:|
| Total synthetic samples | 8 |
| Samples with mapped XRD features | 3 |
| Samples without XRD features | 5 |
| Measured resistance samples | 6 |
| Above-range resistance samples | 2 |

Missing XRD information is retained as missing rather than replaced with fabricated values.

### Automated Testing

```bash
python -m pytest tests/test_integration_demo.py -v
```

The test validates the artificial sample relationships, XRD feature availability, numerical resistance values and preservation of missing observations.

### Example Output

![Synthetic TiO2 resistance comparison](demo/assets/synthetic_resistance_comparison.png)

*Comparison of eight entirely synthetic samples. Blue markers represent geometric midpoints of measured resistance intervals, with vertical lines showing the interval bounds. Red annotations identify above-range observations without assigning them numerical resistance values.*

### Key Features

- **Data validation:** Verify sample identifiers, measurement statuses and numerical intervals.
- **Interval analysis:** Calculate geometric midpoints for measured resistance intervals.
- **Missing and censored data handling:** Preserve above-range observations without inventing numerical values.
- **Scientific visualisation:** Compare resistance across samples using logarithmic axes.
- **Automated testing:** Validate sample counts, interval calculations, measurement statuses and generated outputs.

### Run the Demonstration

Generate the synthetic dataset:

```bash
python demo/generate_synthetic_resistance.py
```

Run the analysis:

```bash
python analyse_resistance_demo.py
```

Generated outputs are saved in `demo/results/resistance/`.

### Run the Automated Test

```bash
python -m pytest tests/test_resistance_demo.py -v
```

All resistance measurements in this demonstration are artificial and do not represent experimental findings.

## Key Features

- **Automated data processing:** Import and analyse multiple XRD `.xy` files.
- **Data validation:** Check missing values, non-finite measurements and diffraction-angle ordering.
- **Adaptive peak detection:** Estimate measurement noise and identify candidate peaks using SciPy.
- **Scientific visualisation:** Generate logarithmic-intensity diffraction plots with automatically adjusted peak labels.
- **Quality-control reporting:** Export detected peaks, processing statistics and file-level error information.
- **Reproducibility:** Generate synthetic datasets and run an automated integration test.

## Technologies

| Technology | Application |
|---|---|
| Python | Analysis and workflow automation |
| Pandas | Data processing and quality checks |
| NumPy | Numerical calculations |
| SciPy | Signal processing and peak detection |
| Matplotlib | Scientific plotting |
| adjustText | Automated annotation placement |
| pytest | Integration testing |

## Quick Start

### 1. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 2. Generate synthetic datasets

```bash
python demo/generate_synthetic_xrd.py
```

This creates three reproducible synthetic diffraction patterns with Gaussian peaks, baseline intensity and random noise.

### 3. Run the analysis

```bash
python analyse_xrd.py --input-dir demo/data --output-dir demo/results
```

### 4. Run the automated test

```bash
python -m pytest tests/test_xrd_demo.py -v
```

The synthetic integration test has passed in local testing.

## Generated Outputs

The demonstration produces:

| Output | Description |
|---|---|
| `demo/results/figures/` | Annotated XRD plots |
| `demo/results/peaks/` | CSV files containing candidate peak positions and properties |
| `demo/results/tables/XRD_data_quality_summary.csv` | Batch processing and quality-control summary |

For the three supplied synthetic datasets, the workflow produces three diffraction figures, three peak tables and one quality summary.

Generated results are excluded from Git tracking, apart from the example figure intentionally included in `demo/assets/`.


## Project Structure

```text
TiO2-XRD-Analysis-Portfolio/
├── analyse_xrd.py
├── analyse_resistance_demo.py
├── integrate_synthetic_results.py
├── visualise_integrated_demo.py
├── demo/
│   ├── assets/
│   │   ├── synthetic_tio2_A_XRD.png
│   │   ├── synthetic_resistance_comparison.png
│   │   └── synthetic_data_availability.png
│   ├── data/
│   │   ├── synthetic_tio2_A.xy
│   │   ├── synthetic_tio2_B.xy
│   │   ├── synthetic_tio2_C.xy
│   │   ├── synthetic_resistance.csv
│   │   └── synthetic_sample_mapping.csv
│   ├── generate_synthetic_xrd.py
│   ├── generate_synthetic_resistance.py
│   └── generate_synthetic_mapping.py
├── tests/
│   ├── test_xrd_demo.py
│   ├── test_resistance_demo.py
│   └── test_integration_demo.py
├── requirements.txt
├── README.md
└── .gitignore
```

## How the Analysis Works

### 1. Data Import and Validation

Read two-column diffraction files and verify numerical consistency and strictly increasing diffraction angles.

### 2. Noise Estimation

Estimate the noise level from differences between adjacent intensity measurements using a median absolute deviation-based method.

### 3. Peak Detection

Use `scipy.signal.find_peaks` with a noise-dependent prominence threshold and minimum peak width to identify candidate peaks.

### 4. Scientific Visualisation

Generate diffraction patterns over 10–80° (2θ), display positive intensities on a logarithmic scale and automatically annotate the most prominent peaks.

### 5. Reporting and Quality Control

Export detected-peak tables and batch quality-control summaries, including the number of measurements, estimated noise, detection thresholds, detected peaks and processing status.

## Scientific Limitations

- The supplied datasets are synthetic and are not experimental measurements.
- Peak positions, heights and widths are illustrative and do not establish material properties.
- Automated peak detection alone cannot identify or confirm crystallographic phases.
- Noise estimation is approximate and may be influenced by diffraction features.
- The synthetic demonstration does not independently validate the broader research findings.

## Research Background and Data Availability

The project was informed by undergraduate materials chemistry research involving transition-metal-doped TiO₂ thin films.

Original university experimental measurements, sample metadata, figures and numerical results are not included in this repository.

This portfolio demonstrates reproducible XRD processing using artificial data. The broader private research project also contains electrical resistance, Hall-effect, Rutherford backscattering spectrometry (RBS) and structural-comparison workflows.

## Future Improvements

- Expand automated numerical and edge-case tests.
- Introduce configurable peak-detection parameters.
- Document additional input formats.
- Extend synthetic demonstrations to related analytical workflows.