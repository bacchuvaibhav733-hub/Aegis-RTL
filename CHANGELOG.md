# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-06-14

### Added
- Core AI-driven Hardware Trojan detection engine (`Aegis-RTL`).
- Structural and semantic feature extraction module for Verilog HDL (`RTLFeatureExtractor`).
- Synthetic dataset generation pipeline to simulate Trust-HUB trojan characteristics.
- Random Forest training pipeline achieving high precision and recall on synthetic data.
- Command-line interface (`cli.py`) for analyzing user-provided Verilog files.
- `clean_alu.v` and `trojan_alu.v` example modules for demonstration.
- Comprehensive `pytest` suite for feature extraction and inference logic.
- GitHub Actions workflow for automated testing, linting, and continuous integration.
- Full architectural and methodological documentation.
