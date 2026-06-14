# Architecture & System Design

Aegis-RTL is built on a modular pipeline designed to be easily extensible to new Hardware Description Languages (like VHDL) and advanced Deep Learning models.

## Pipeline Overview

```mermaid
graph TD
    A[Verilog Source Code] --> B(RTL Feature Extractor)
    B --> C{Feature Vector}
    
    subdataset[Dataset Generation]
    C_Clean[Clean Specs] --> D(Dataset Generator)
    C_Trojan[Trojan Specs] --> D
    D --> E[(Synthetic Benchmark Dataset)]
    E --> F[Model Training Pipeline]
    F --> G([Trained Random Forest Model])
    end
    
    subinference[Inference]
    C --> H[Trojan Detector CLI]
    G --> H
    H --> I[Threat Score & Verdict]
    end
```

## Component Modules

### 1. `RTLFeatureExtractor` (`src/feature_extraction.py`)
This module is responsible for statically analyzing Verilog files without requiring full logic synthesis. It uses regular expression heuristics to extract structural properties.
**Key Features Extracted:**
*   `num_always_blocks`, `num_assign_statements` (Logic Complexity)
*   `num_conditional_branches` (Trigger hiding indicators)
*   `num_nets`, `nets_per_io` (Routing density)
*   `suspicious_constant_checks` (Payload activation triggers)

### 2. `Dataset Generator` (`src/dataset_generator.py`)
Due to the scarcity of large, open-source Hardware Trojan datasets, this module uses statistical distributions observed in the **Trust-HUB benchmarks** to synthesize realistic feature vectors.

### 3. `Trojan Classifier` (`src/train_model.py`)
A `RandomForestClassifier` selected for its high interpretability in feature importance—a crucial requirement for Hardware Security where engineers need to understand *why* a module was flagged.

### 4. `Inference CLI` (`src/cli.py`)
Provides an easy-to-use interface for CI/CD pipelines to automatically analyze RTL files during Pull Requests, optionally outputting machine-readable JSON formats.
