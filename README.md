
# TiO₂ Structural & Electrical Data Analysis | Python Portfolio

**XRD Peak Detection · Electrical Resistance · Data Integration · Automated Validation**

A Python-based scientific data-analysis portfolio demonstrating automated X-ray diffraction (XRD) processing, electrical resistance analysis and integration of materials-characterisation datasets.

The project builds on my experience in materials chemistry research and demonstrates transferable skills in **Python programming, Pandas data processing, scientific computing, data validation, workflow automation and analytical reporting**.

All datasets included in this repository are synthetic. No original university experimental measurements or research results are distributed.

## 1. XRD Analysis and Peak Detection

### Overview

The XRD workflow processes diffraction patterns stored as `.xy` files, detects candidate peaks and generates annotated figures and quality-control reports.

Key capabilities:

- **Data validation:** Check numerical measurements, missing values and increasing diffraction angles.
- **Noise estimation:** Estimate noise using the median absolute deviation of adjacent intensity differences.
- **Automated peak detection:** Identify candidate peaks using `scipy.signal.find_peaks`.
- **Scientific visualisation:** Generate logarithmic-intensity plots with automatically positioned peak labels.
- **Reporting:** Export candidate peak tables and batch quality-control summaries.

### Example Output

![Synthetic TiO2 XRD pattern](demo/assets/synthetic_tio2_A_XRD.png)

*Artificial TiO₂-like diffraction pattern showing automatically detected candidate peaks. No experimental measurements are included.*

### Quantitative Peak-Detection Validation

The algorithm was evaluated against **15 known synthetic peak positions** across three artificial XRD datasets.

| Metric | Result |
|---|---:|
| Synthetic datasets | 3 |
| Expected peaks | 15 |
| Matched peaks | 15 |
| Additional detected peaks | 0 |
| Precision | 100% |
| Recall | 100% |
| Matching tolerance | ±0.10° |

The automated validation uses one-to-one matching between expected and detected peak positions.

**Important:** These results describe the supplied synthetic datasets only. They do not establish the algorithm's general accuracy on experimental XRD measurements.

### Peak-Position Error Visualisation

![Synthetic XRD peak-detection accuracy](demo/assets/synthetic_peak_accuracy.png)

*Signed peak-position errors across three synthetic diffraction
datasets. The horizontal reference line represents zero error,
and dashed lines indicate the ±0.10° matching tolerance.*

The visualisation compares detected peak positions with known
artificial reference positions and reports precision, recall,
mean absolute error and maximum absolute error.

All results are based exclusively on synthetic data.

## 2. Electrical Resistance Analysis

### Overview

This workflow validates and visualises electrical resistance measurements using an entirely synthetic dataset of eight TiO₂-like samples.

It demonstrates handling of numerical measurement intervals and observations that exceed instrument measurement limits.

Key capabilities:

- **Measurement validation:** Check sample identifiers, statuses and interval boundaries.
- **Interval calculations:** Calculate geometric midpoints for valid measured intervals.
- **Above-range handling:** Preserve instrument-limit observations without assigning unsupported numerical values.
- **Comparative visualisation:** Display resistance intervals on a logarithmic scale.
- **Automated testing:** Check calculations, measurement statuses and expected outputs.

### Example Output

![Synthetic resistance comparison](demo/assets/synthetic_resistance_comparison.png)

*Comparison of eight artificial samples. Blue markers indicate geometric midpoints, vertical lines represent resistance intervals, and red annotations indicate above-range observations.*

### Demonstration Results

| Metric | Result |
|---|---:|
| Synthetic samples | 8 |
| Measured resistance intervals | 6 |
| Above-range observations | 2 |

Above-range measurements are treated as measurement-status information, not as zero resistance or ordinary missing values.

## 3. Integrated Materials Data Analysis

### Overview

This workflow combines synthetic XRD peak features and electrical resistance measurements using Pandas.

Because the two demonstration datasets use different identifiers, an explicit artificial mapping table defines their relationships.

Key capabilities:

- **Data integration:** Merge multiple datasets using Pandas.
- **Sample matching:** Validate explicit sample mappings and unique identifiers.
- **Missing-data handling:** Preserve records without corresponding XRD information.
- **Quality assurance:** Verify joined records, measurement statuses and feature availability.
- **Analytical reporting:** Export a consolidated dataset for further analysis.

### Example Output — Data Availability

![Synthetic materials data availability](demo/assets/synthetic_data_availability.png)

*Data-availability matrix for eight artificial samples. Green indicates available measurements or features; orange indicates resistance above the instrument range; grey indicates unavailable XRD information.*

### Integration Results

| Metric | Result |
|---|---:|
| Total synthetic samples | 8 |
| Samples with mapped XRD features | 3 |
| Samples without mapped XRD features | 5 |
| Samples with measured resistance | 6 |
| Samples with above-range resistance | 2 |

All eight resistance records are retained after integration.

Missing XRD features remain missing rather than being replaced with fabricated values.

**Scientific consideration:** The sample relationships are artificial and do not represent observed relationships between material structure and electrical properties.

## 4. Technologies

| Technology | Application |
|---|---|
| Python | Scientific programming and workflow automation |
| Pandas | Data cleaning, validation, joining and reporting |
| NumPy | Numerical calculations and array processing |
| SciPy | Signal processing and candidate peak detection |
| Matplotlib | Scientific visualisation |
| adjustText | Automatic peak-label positioning |
| pytest | Automated workflow and numerical validation |

## 5. Quick Start

### Install Dependencies

From the project root:

```bash
python -m pip install -r requirements.txt
```

### Generate Synthetic Data

```bash
python demo/generate_synthetic_xrd.py
python demo/generate_synthetic_resistance.py
python demo/generate_synthetic_mapping.py
```

### Run XRD Analysis

```bash
python analyse_xrd.py --input-dir demo/data --output-dir demo/results
```

### Generate the Peak-Detection Accuracy Visualisation

After running the XRD analysis:

```bash
python visualise_peak_accuracy.py
```

The figure is saved to `demo/assets/synthetic_peak_accuracy.png`.

### Run Electrical Resistance Analysis

```bash
python analyse_resistance_demo.py
```

### Integrate the Datasets

```bash
python integrate_synthetic_results.py
```

### Generate the Data-Availability Visualisation

```bash
python visualise_integrated_demo.py
```

All generated outputs are saved under `demo/results/`, which is excluded from Git tracking.

## 6. Automated Testing

The repository includes four automated pytest tests covering the three analytical workflows.

| Test | Purpose |
|---|---|
| `test_xrd_demo.py` | Verify XRD processing and generated outputs |
| `test_xrd_peak_accuracy.py` | Validate synthetic peak matching, precision, recall and position tolerance |
| `test_resistance_demo.py` | Validate resistance intervals, statuses and midpoint calculations |
| `test_integration_demo.py` | Verify dataset joins, missing information and integrated visualisation |

Run the complete suite:

```bash
python -m pytest tests/ -v
```

The tests use reproducible synthetic datasets and check the behaviour of the analytical workflows.

They do not independently establish the scientific validity of results from experimental measurements.

## 7. Generated Outputs

| Output | Description |
|---|---|
| `demo/results/figures/` | Annotated XRD figures |
| `demo/results/peaks/` | Detected XRD peak tables |
| `demo/results/tables/` | XRD quality-control summary |
| `demo/results/resistance/` | Resistance summary and comparison figure |
| `demo/results/integrated/` | Consolidated dataset and availability figure |

Selected synthetic figures are retained in `demo/assets/` so they can be viewed directly on GitHub.

## 8. Project Structure

```text
TiO2-XRD-Analysis-Portfolio/
├── analyse_xrd.py
├── analyse_resistance_demo.py
├── integrate_synthetic_results.py
├── visualise_integrated_demo.py
├── visualise_peak_accuracy.py
├── demo/
│   ├── assets/
│   │   ├── synthetic_tio2_A_XRD.png
│   │   ├── synthetic_resistance_comparison.png
│   │   ├── synthetic_data_availability.png
│   │   └── synthetic_peak_accuracy.png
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
│   ├── test_xrd_peak_accuracy.py
│   ├── test_resistance_demo.py
│   └── test_integration_demo.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 9. Scientific Limitations

- All included measurements and sample mappings are artificial.
- The synthetic dataset is small and not intended for statistical inference about real materials.
- Automated diffraction-peak detection does not independently confirm crystallographic phases.
- Noise estimation is approximate and may be affected by diffraction features.
- The resistance midpoints are descriptive values calculated from intervals, not independent experimental measurements.
- Above-range resistance observations cannot be treated as exact numerical measurements.
- Artificial XRD-to-resistance mappings do not demonstrate physical structure–property relationships.

## 10. Research Background and Data Availability

This portfolio was informed by undergraduate materials chemistry research involving transition-metal-doped TiO₂ thin films for potential fuel-cell separator applications.

The broader research experience included XRD analysis, electrical resistance measurements, Hall-effect characterisation and Rutherford backscattering spectrometry (RBS).

The repository contains reproducible synthetic demonstrations of analytical methods, rather than the original university experimental dataset.

Original measurements, confidential sample metadata, unpublished experimental figures and research-specific numerical results are not distributed.

## 11. Future Improvements

- Expand numerical and edge-case tests.
- Introduce more configurable peak-detection parameters.
- Support additional scientific data formats.
- Extend the synthetic examples to Hall-effect and compositional analysis.
