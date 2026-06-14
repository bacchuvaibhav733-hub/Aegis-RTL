import os
import pandas as pd
import numpy as np

def generate_synthetic_dataset(output_path: str, num_samples: int = 1000):
    """
    Generates a synthetic dataset mimicking Verilog structural features
    from both clean and hardware-trojan infected RTL designs.
    
    This is based on observations from benchmarks like Trust-HUB, where
    trojans typically introduce:
    - Slightly higher gate/net counts
    - Extraneous conditional branches (trigger logic)
    - Suspicious constant comparisons
    """
    np.random.seed(42) # For reproducibility
    
    data = []
    labels = []
    
    # Generate Clean Samples
    num_clean = int(num_samples * 0.6)
    for _ in range(num_clean):
        # Base architecture size (small to medium modules)
        scale = np.random.uniform(0.5, 3.0)
        
        inputs = int(np.random.normal(16 * scale, 4))
        outputs = int(np.random.normal(16 * scale, 4))
        inputs = max(1, inputs)
        outputs = max(1, outputs)
        
        row = {
            "num_always_blocks": int(np.random.normal(4 * scale, 1)),
            "num_assign_statements": int(np.random.normal(10 * scale, 3)),
            "num_conditional_branches": int(np.random.normal(5 * scale, 2)),
            "num_nets": int(np.random.normal(50 * scale, 10)),
            "num_inputs": inputs,
            "num_outputs": outputs,
            "suspicious_constant_checks": int(np.random.choice([0, 1], p=[0.95, 0.05])), # Rare in clean
        }
        
        # Derived features
        row["nets_per_io"] = row["num_nets"] / (inputs + outputs)
        
        # Ensure non-negative
        for k in row:
            row[k] = max(0, row[k])
            
        data.append(row)
        labels.append(0) # 0 = Clean
        
    # Generate Trojan-Infected Samples
    num_trojan = num_samples - num_clean
    for _ in range(num_trojan):
        scale = np.random.uniform(0.5, 3.0)
        
        inputs = int(np.random.normal(16 * scale, 4))
        outputs = int(np.random.normal(16 * scale, 4))
        inputs = max(1, inputs)
        outputs = max(1, outputs)
        
        row = {
            # Trojans introduce extra logic (trigger & payload)
            "num_always_blocks": int(np.random.normal(4 * scale + 1.5, 1)),
            "num_assign_statements": int(np.random.normal(10 * scale + 4, 3)),
            # Triggers often require nested ifs/conditions
            "num_conditional_branches": int(np.random.normal(5 * scale + 6, 2)),
            # Extra nets for trigger routing
            "num_nets": int(np.random.normal(50 * scale + 25, 10)),
            "num_inputs": inputs,
            "num_outputs": outputs,
            # Trojans frequently compare counters to large specific constants
            "suspicious_constant_checks": int(np.random.poisson(2.5)), 
        }
        
        row["nets_per_io"] = row["num_nets"] / (inputs + outputs)
        
        for k in row:
            row[k] = max(0, row[k])
            
        data.append(row)
        labels.append(1) # 1 = Trojan
        
    df = pd.DataFrame(data)
    df["label"] = labels
    
    # Shuffle dataset
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"[+] Generated synthetic dataset at {output_path} with {len(df)} samples.")

if __name__ == "__main__":
    generate_synthetic_dataset("data/processed/trojan_dataset.csv", num_samples=1500)
