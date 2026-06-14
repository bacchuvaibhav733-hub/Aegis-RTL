import os
import joblib
import pandas as pd
from typing import Dict, Any, Tuple
from .feature_extraction import RTLFeatureExtractor

class TrojanDetector:
    def __init__(self, model_path: str):
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model not found at {model_path}. Please train the model first.")
        self.model = joblib.load(model_path)
        self.extractor = RTLFeatureExtractor()
        
    def analyze_file(self, filepath: str) -> Tuple[bool, float, Dict[str, float]]:
        """
        Analyzes a single Verilog file and predicts if it contains a Trojan.
        Returns: (is_trojan, probability, features)
        """
        features = self.extractor.extract_features(filepath)
        
        # Ensure feature order matches training dataset
        feature_order = [
            "num_always_blocks", 
            "num_assign_statements", 
            "num_conditional_branches", 
            "num_nets", 
            "num_inputs", 
            "num_outputs", 
            "suspicious_constant_checks", 
            "nets_per_io"
        ]
        
        # Create a DataFrame for prediction
        feature_vector = {k: [features.get(k, 0)] for k in feature_order}
        df = pd.DataFrame(feature_vector)
        
        prediction = self.model.predict(df)[0]
        probability = self.model.predict_proba(df)[0][1] # Probability of class 1 (Trojan)
        
        return (bool(prediction == 1), probability, features)
