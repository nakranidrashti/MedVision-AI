# MedVision AI
### AI-Based Medical Image Analysis & Clinical Report Generation System

MedVision AI is a research-oriented project focused on analyzing chest radiographs and generating structured clinical report drafts using Artificial Intelligence.

The project aims to explore the integration of Deep Learning for medical image analysis and Natural Language Processing for clinical report generation.

## Project Objectives

- Analyze chest X-ray images.
- Explore clinically relevant findings from radiology images.
- Generate structured clinical report drafts.
- Compare generated reports with existing radiologist reports.
- Evaluate model performance and report quality.

## Current Development Status

**Week 01 — Dataset Selection and Audit: Completed**

The IU X-Ray dataset was selected for the initial development phase.

| Dataset Metric | Count |
|---|---:|
| Chest X-ray images | 7,470 |
| XML reports | 3,955 |
| Matched image references | 7,470 |
| Unique image references | 7,470 |
| Duplicate image references | 0 |

All six structural manifest validation checks passed.

## Technology Stack

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Pillow
- Jupyter Notebook
- XML Processing
- Deep Learning and NLP (planned development stages)

## Project Structure

```text
MedVision AI/
│
├── data/
│   ├── raw/
│   │   ├── images/
│   │   └── reports/
│   └── processed/
│
├── notebooks/
│   └── dataset_exploration.ipynb
│
├── src/
│   ├── config.py
│   ├── dataset_loader.py
│   ├── report_parser.py
│   ├── metadata_audit.py
│   ├── metadata_schema_audit.py
│   ├── manifest_builder.py
│   └── manifest_validator.py
│
├── outputs/
│   ├── manifests/
│   └── audit_reports/
│
├── logs/
├── requirements.txt
├── .gitignore
└── README.md
```

## Dataset

**IU X-Ray (Indiana University Chest X-Ray Dataset)**

The dataset contains chest radiograph images and corresponding XML-formatted radiology reports.

- [Download Images](https://openi.nlm.nih.gov/imgs/collections/NLMCXR_png.tgz)
- [Download Reports](https://openi.nlm.nih.gov/imgs/collections/NLMCXR_reports.tgz)
- [Explore Open-i](https://openi.nlm.nih.gov/)

The raw dataset is not included in this GitHub repository. Users must obtain it separately and follow the applicable dataset license.

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd "MedVision AI"
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Place the extracted dataset files in:

```text
data/raw/images/
data/raw/reports/
```

## Running the Project

Generate image and report manifests:

```bash
python -m src.manifest_builder
```

Validate the generated manifests:

```bash
python -m src.manifest_validator
```

Explore the dataset using:

```text
notebooks/dataset_exploration.ipynb
```

## Important Dataset Limitations

- Some reports do not contain Findings or Impression sections.
- Verified patient-level identifiers were not established in the inspected metadata.
- Individual image projections cannot reliably be identified from study-level captions.
- MeSH labels require clinical curation before use as classification targets.
- Structural validation does not establish clinical accuracy or model-training readiness.

## Responsible Use

This is an educational and research project, not a clinically validated diagnostic system. Its outputs must not replace professional medical interpretation.

The inspected dataset metadata indicates a Creative Commons BY-NC-ND 4.0 license. Review the license terms before redistribution, derivative works, model distribution, or commercial use.

## Project Roadmap

- [x] Week 01 — Dataset Selection and Audit
- [ ] Week 02 — Data Cleaning and Exploratory Analysis
- [ ] Week 03 — Image Preprocessing
- [ ] Week 04 — Deep Learning Model Development
- [ ] Week 05 — Clinical Report Generation
- [ ] Week 06 — Model Evaluation and Integration

---

**MedVision AI — Analyze Images. Understand Findings. Generate Clinical Reports.**