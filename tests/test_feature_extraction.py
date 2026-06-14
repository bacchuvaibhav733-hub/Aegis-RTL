import os
import pytest
from src.feature_extraction import RTLFeatureExtractor

def test_extract_clean_alu():
    extractor = RTLFeatureExtractor()
    filepath = "examples/clean_alu.v"
    
    if os.path.exists(filepath):
        features = extractor.extract_features(filepath)
        assert features["num_inputs"] == 3
        assert features["num_outputs"] == 2
        assert features["suspicious_constant_checks"] == 0
        assert features["num_always_blocks"] == 1

def test_extract_trojan_alu():
    extractor = RTLFeatureExtractor()
    filepath = "examples/trojan_alu.v"
    
    if os.path.exists(filepath):
        features = extractor.extract_features(filepath)
        assert features["suspicious_constant_checks"] > 0
        assert features["num_always_blocks"] == 2
