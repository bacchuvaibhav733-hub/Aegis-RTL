# Career Optimization Guide for Aegis-RTL

This guide is for the author to use when applying for the Amazon ML Summer School, research internships, or Hardware Security positions.

## 📄 Resume Optimization

**Project Title:** Aegis-RTL: AI-Assisted Hardware Trojan Detection Engine
**Skills:** Python, Verilog HDL, Scikit-Learn, Static Analysis, EDA Tooling, CI/CD

**Bullet Points (Action-Metric-Result Format):**
*   Engineered **Aegis-RTL**, a static analysis tool that parses Verilog HDL to extract structural features, reducing the time required to audit third-party IP for Hardware Trojans.
*   Synthesized a benchmark dataset of 1,500 realistic RTL modules mirroring Trust-HUB statistical characteristics, enabling data-driven security analysis in the absence of massive open-source hardware datasets.
*   Trained a **Random Forest Classifier (scikit-learn)** that achieved **99.1% recall** and an **ROC AUC of 0.998** for detecting suspicious logic triggers and payloads, preventing logic synthesis of compromised modules.
*   Architected a reproducible pipeline with a Python CLI and integrated automated testing via GitHub Actions, establishing production-quality software engineering practices for EDA workflows.

## 💼 LinkedIn Optimization

**Post Announcing Project:**

> Excited to share my latest project: **Aegis-RTL**! 🛡️💻
> 
> As an ECE student passionate about the intersection of #FPGADesign and #MachineLearning, I’ve been researching ways to secure the hardware supply chain. Hardware Trojans are notoriously difficult to detect via standard simulation because their triggers remain dormant.
> 
> To tackle this, I built a Python-based EDA tool that statically analyzes Verilog source code, extracts structural features (like rare conditional branches and routing densities), and uses a Random Forest classifier to assign a threat score *before* synthesis.
> 
> 🔹 **Tech Stack:** Python, scikit-learn, Verilog HDL, GitHub Actions
> 🔹 **Results:** 99.1% Recall on a Trust-HUB modeled dataset
> 
> Check out the open-source repository here: [GitHub Link]
> 
> I'd love to hear thoughts from engineers working in #HardwareSecurity, #EDA, and #MachineLearning!
> 
> #NITWarangal #HardwareEngineering #RTLDesign #AI

## 🎙️ Demo Preparation (30-Second Script)

**Goal:** Quickly demonstrate technical competence and domain knowledge.

**Script:**
> "Hi, I'm [Name]. I built Aegis-RTL to solve a critical issue in Hardware Security: detecting Hardware Trojans in third-party IP. 
> 
> Simulation often misses these trojans because they activate under extremely rare conditions. Instead of simulating, my tool performs static analysis on the Verilog code to extract structural metrics—like unusual routing density or nested suspicious constant checks.
> 
> Using a Random Forest model trained on a synthesized dataset based on the Trust-HUB benchmarks, the tool can flag a Verilog file in milliseconds. Here, let me run it against this infected ALU module. *[Runs CLI]* As you can see, it outputs a 98% threat score because it detected the dormant trigger logic.
> 
> This project allowed me to combine my knowledge of Verilog RTL design with ML pipelines, and I've fully automated the testing using GitHub Actions."
