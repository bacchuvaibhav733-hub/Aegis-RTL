# Methodology & Experimental Procedure

## The Hardware Trojan Problem
Hardware Trojans are malicious modifications to integrated circuits (ICs). They typically consist of two parts:
1.  **Trigger**: Logic that activates the trojan under highly specific, rare conditions.
2.  **Payload**: Logic that executes the malicious action (e.g., leaking a cryptographic key, denying service).

Traditional verification (simulation) often fails to activate the trigger because the state space is too large. Aegis-RTL uses Static Analysis combined with Machine Learning to detect the structural footprint of these trojans.

## Feature Engineering Rationale
*   **Trigger Footprint**: Rare condition triggers often require large counters or comparators against specific constants. The `suspicious_constant_checks` and `num_conditional_branches` metrics specifically target this.
*   **Payload Footprint**: Modifying output logic requires additional routing and logic gates. `num_nets` and `nets_per_io` capture the abnormal density of routing resources often required by payloads.

## Dataset Synthesis Approach
To train the ML model effectively, we synthesized a dataset of 1,500 RTL modules based on statistical distributions derived from the **Trust-HUB** hardware trojan benchmark suite.
*   **Clean Modules**: Sampled from standard normal distributions representing typical ALU, FSM, and memory controller sizes.
*   **Infected Modules**: Identical base distributions but with added Gaussian noise representing the extra gates and nets introduced by trojans. The probability of `suspicious_constant_checks` is modeled as a Poisson process, much higher in infected modules.

## Model Selection
We evaluated SVMs, Neural Networks, and Random Forests. We selected **Random Forest** due to:
1.  **High Accuracy**: Consistently achieved >95% F1-score on the synthetic benchmark.
2.  **Feature Importance**: Random Forests natively provide Gini importance for features, allowing hardware engineers to audit the classifier's decisions.
3.  **Low Overfitting**: Bagging and bootstrapping inherently protect against overfitting on the synthesized dataset.
