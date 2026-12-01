# TiO₂ Thin-Film Structural and Electrical Analysis

**Python | Scientific Data Analysis | Automation | Materials Characterisation**

## Overview

A Python-based scientific data-analysis project developed to automate the processing, validation and visualisation of structural and electrical measurements from transition-metal-doped titanium dioxide (TiO₂) thin films.

The project builds on undergraduate research conducted at the University of Tokyo, investigating TiO₂ thin films for potential fuel-cell separator applications. It has since been extended into an independent Python data-analysis portfolio project.

The workflows demonstrate practical skills in **Python programming, data cleaning, quality assurance, statistical signal processing, scientific visualisation and process automation**.

## Project Objectives

- Automate X-ray diffraction (XRD) processing and candidate peak detection.
- Validate experimental measurements and identify data-quality issues.
- Compare electrical resistance across material compositions and preparation conditions.
- Integrate structural, compositional and electrical measurements.
- Generate reproducible figures, CSV summaries and analysis reports.

## Technical Stack

| Technology | Application |
|---|---|
| Python | Scientific programming and workflow automation |
| Pandas | Data cleaning, validation and integration |
| NumPy | Numerical calculations and array processing |
| SciPy | Signal processing and peak detection |
| Matplotlib | Scientific plotting and comparative visualisation |
| adjustText | Automatic plot annotation positioning |
| pytest | Automated workflow testing |

## Analysis Workflows

### 1. XRD Processing and Peak Detection

The main XRD workflow processes `.xy` files containing diffraction-angle and intensity measurements.

Key features include:

- Validating numerical values and diffraction-angle ordering.
- Estimating measurement noise using robust statistics.
- Detecting candidate diffraction peaks using `scipy.signal.find_peaks`.
- Recording peak positions, prominence and widths.
- Generating annotated XRD figures.
- Exporting peak tables and batch quality-control summaries.

A separate individual-sample analysis workflow also supports preliminary screening against approximate anatase TiO₂ reference positions.

**Scientific limitation:** Automated peak detection and reference-position matching do not independently confirm crystallographic phases.

### 2. Electrical Resistance Analysis

Python workflows organise and compare resistance measurements across dopants, concentrations and crystallinity categories.

The analysis distinguishes measured resistance intervals from observations exceeding instrument limits, avoiding the assignment of misleading numerical values to above-range measurements.

### 3. Hall-Effect and RBS Analysis

Dedicated scripts analyse electrical and compositional characterisation data, including:

- Nominal and measured dopant concentrations.
- Electrical resistivity.
- Carrier density and mobility.
- Consistency between related physical quantities.

### 4. Structural and Electrical Data Integration

Pandas-based workflows combine measurements and sample metadata across characterisation methods.

Validation includes sample matching, duplicate checks, missing values, exclusion criteria and measurement-status handling.

The integrated workflow has been executed successfully on 14 research samples. The underlying measurements and output tables remain private.

### 5. Comparative Visualisation

Additional workflows generate comparisons of:

- XRD patterns across different dopants.
- Ta-doping and Mo-precursor concentration series.
- Diffraction features within selected angular regions.
- Resistance across sample compositions and crystallinity categories.

These workflows require private experimental data and are not independently reproducible from the synthetic demonstration alone.

## Reproducible Synthetic XRD Demonstration

A synthetic dataset demonstrates the principal XRD-processing workflow without exposing restricted experimental measurements.

The generator creates three artificial diffraction patterns containing Gaussian peaks, baseline intensity and reproducible random noise.

### Installation

From the project root:

```bash
python -m pip install -r requirements.txt
```

### Generate synthetic data

```bash
python demo/generate_synthetic_xrd.py
```

### Run XRD analysis

```bash
python analyse_xrd.py --input-dir demo/data --output-dir demo/results
```

### Expected outputs

The workflow generates:

- Three individual XRD figures.
- Three CSV tables containing detected candidate peaks.
- One batch quality-control summary CSV.

These outputs are written to `demo/results/`.

All demonstration measurements are artificial and must not be interpreted as experimental findings.

## Automated Testing

An integration test checks whether the synthetic-data analysis workflow executes successfully and produces its expected output files.

Run:

```bash
python -m pytest tests/test_xrd_demo.py -v
```

**Latest local verification:** One automated test passed. The individual experimental XRD-processing workflow also completed successfully on 17 private measurement files.

These checks demonstrate workflow execution, not independent validation of every scientific interpretation or numerical result.

## Project Structure

```text
tio2-thin-film-analysis/
├── analyse_xrd.py
├── analyse_xrd_single.py
├── analyse_Ta_resistance.py
├── analyse_Mo_results.py
├── analyse_hall_rbs.py
├── integrate_tio2_results.py
├── compare_Ta_doping.py
├── compare_Mo_concentration.py
├── compare_dopant_resistance.py
├── compare_dopant_xrd.py
├── compare_crystallinity_resistance.py
├── compare_peaks.py
├── offset_xrd.py
├── demo/
│   ├── generate_synthetic_xrd.py
│   ├── data/
│   │   ├── synthetic_tio2_A.xy
│   │   ├── synthetic_tio2_B.xy
│   │   └── synthetic_tio2_C.xy
│   └── results/                 # Generated, ignored
├── tests/
│   └── test_xrd_demo.py
├── data/                        # Private research inputs
├── results/                     # Private research outputs
├── README.md
├── requirements.txt
└── .gitignore
```

**Note:** This tree represents the local development workspace. Some research scripts and data directories are excluded from Git tracking. The tree does not imply that every file is available in a public release.

## Data Availability and Confidentiality

The original project uses experimental measurements originating from university research.

Original measurement files, sample-level metadata, research figures and numerical results are excluded from the intended public release because publication permission has not been confirmed.

The existing research repository remains private. Any public portfolio release will use reviewed and authorised files with fresh Git history.

The synthetic demonstration is provided separately to illustrate the XRD workflow without relying on university measurements.

## Limitations

- Original research analyses cannot be independently reproduced without authorised input data.
- Small experimental datasets limit statistical inference.
- Two-point resistance measurements may be affected by sample geometry and contact resistance.
- Nominal and measured dopant concentrations may differ.
- Automated peak detection does not independently identify crystallographic phases.
- The robust noise estimator is approximate and may be affected by diffraction features.
- Some measurements exceed instrument limits or have incomplete metadata.
- The publicly reproducible demonstration currently covers the main XRD-processing workflow rather than the complete research pipeline.

## Future Improvements

- Add unit tests for numerical calculations and data validation.
- Document input schemas and measurement units.
- Expand synthetic demonstrations to additional analytical workflows.
- Improve configuration of sample selection and analysis thresholds.
- Standardise structural classification terminology.
- Expand automated diagnostics and scientific validation.

## Project Context

Developed from undergraduate materials chemistry research at the University of Tokyo and extended as an independent data-analysis project.

The project demonstrates transferable skills in **scientific programming, automation, data-quality assurance, problem-solving, reproducibility and technical communication**.