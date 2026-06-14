# Reproduction Guide

To ensure scientific validity and reproducibility, Aegis-RTL provides a strictly versioned pipeline. Follow these steps to reproduce the experimental results.

## 1. Environment Preparation
We recommend using Python 3.10+ in a dedicated virtual environment.

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## 2. Dataset Generation
The training data is synthesized using `src/dataset_generator.py`. This script implements the statistical modeling of Hardware Trojans based on the Trust-HUB benchmark suite.

```bash
python src/dataset_generator.py
```
**Validation:** Check `data/processed/trojan_dataset.csv` for 1,500 samples with a labels distribution of 60% Clean and 40% Trojan.

## 3. Model Training
Train the Random Forest classifier and generate performance metrics.

```bash
python src/train_model.py
```
**Expected Outputs:**
*   `models/trojan_classifier.pkl`: Serialized model weights.
*   `results/confusion_matrix.png`: Evaluation of True/False Positives.
*   `results/roc_curve.png`: AUC calculation.
*   `results/feature_importance.png`: Interpretability report.

## 4. Verification
Run the automated test suite to verify the integrity of the extraction and inference logic.

```bash
pytest tests/
```

## 5. Continuous Integration
The results can also be reproduced via GitHub Actions. Simply push a commit to the `main` branch, and the `.github/workflows/ci.yml` pipeline will:
1.  Setup a clean Ubuntu environment.
2.  Install all dependencies.
3.  Execute the full generation and training pipeline.
4.  Export the results as an artifact.
