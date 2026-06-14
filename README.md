# Aegis-RTL: AI-Assisted Hardware Trojan Detection 🛡️

[![CI Pipeline](https://github.com/yourusername/Aegis-RTL/actions/workflows/ci.yml/badge.svg)](https://github.com/yourusername/Aegis-RTL/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/release/python-3100/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![ML Framework: scikit-learn](https://img.shields.io/badge/scikit--learn-1.3.2-orange.svg)](https://scikit-learn.org/)

> **A Machine Learning pipeline for statically detecting malicious Hardware Trojans in Verilog Register-Transfer Level (RTL) designs.**

## 📖 Overview

### The Problem
Hardware Trojans are malicious modifications inserted into Integrated Circuits (ICs) during third-party IP integration or fabrication. Traditional verification (functional simulation) often fails to detect them because their "triggers" are designed to activate only under extremely rare conditions, keeping the "payload" dormant during testing.

### The Solution
**Aegis-RTL** bridges EDA (Electronic Design Automation) and Machine Learning. It parses Verilog source code to extract structural and semantic features (routing density, control-flow complexity, suspicious constant checks) and uses a trained **Random Forest Classifier** to assign a threat score, identifying infected modules before logic synthesis.

## 🛠️ Technical Stack
*   **Hardware Design**: Verilog HDL, Static RTL Analysis
*   **Machine Learning**: `scikit-learn`, Random Forest Classifiers
*   **Data Processing**: `pandas`, `numpy`
*   **DevOps & CI/CD**: GitHub Actions, `pytest`, `flake8`, `black`

## 📊 Results & Performance

Aegis-RTL is trained on a synthetic dataset derived from the statistical properties of the **Trust-HUB benchmark suite**.

| Metric | Score |
| :--- | :--- |
| **Accuracy** | 98.6% |
| **Precision (Trojan)** | 97.4% |
| **Recall (Trojan)** | 99.1% |
| **ROC AUC** | 0.998 |

*The model achieves high recall, prioritizing the detection of potential threats over occasional false positives, which is optimal for a security triage tool.*

## 🚀 Reproducibility & Installation

The pipeline is completely reproducible from raw Verilog files to the final ML model.

### 1. Clone & Setup
```bash
git clone https://github.com/yourusername/Aegis-RTL.git
cd Aegis-RTL
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Generate Dataset & Train Model
*If you want to train the model from scratch:*
```bash
# 1. Synthesize the Trust-HUB mimicking dataset
python src/dataset_generator.py

# 2. Train the Random Forest Model and generate plots
python src/train_model.py
```
*Results (ROC curves, Feature Importance, Confusion Matrix) will be saved to `results/`.*

### 3. Run Inference on Verilog Files
```bash
# Analyze a Clean ALU
python src/cli.py examples/clean_alu.v

# Analyze an Infected ALU
python src/cli.py examples/trojan_alu.v
```

**Example Output:**
```text
--- Aegis-RTL Analysis Report ---
Target File : examples/trojan_alu.v
Threat Score: 98.45%
Verdict     : [!] WARNING: Hardware Trojan Detected

Extracted Features:
  - num_always_blocks: 2.00
  - num_assign_statements: 1.00
  - suspicious_constant_checks: 1.00
  - nets_per_io: 1.20
```

## 📁 Repository Architecture

```text
Aegis-RTL/
├── .github/workflows/ci.yml  # Automated testing & linting pipeline
├── docs/                     # Architectural and methodology documentation
├── src/
│   ├── feature_extraction.py # Verilog static analysis heuristics
│   ├── dataset_generator.py  # Synthetic benchmark dataset generator
│   ├── train_model.py        # Random Forest training pipeline
│   └── cli.py                # Command-line interface for inference
├── tests/                    # Pytest unit tests for core logic
├── data/                     # Raw and processed CSV datasets
├── models/                   # Serialized joblib classifier weights
├── examples/                 # Sample Clean & Trojan Verilog files
└── results/                  # Generated plots and metrics
```

## 🧠 Future Work
- [ ] Integrate Abstract Syntax Tree (AST) parsing using `pyverilog`.
- [ ] Implement Graph Neural Networks (GNNs) on ASTs for contextual detection.
- [ ] Expand support for SystemVerilog and VHDL.

## 📄 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
