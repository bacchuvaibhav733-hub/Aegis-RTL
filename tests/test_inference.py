import os
import pytest
from src.inference import TrojanDetector

def test_inference_model_loading():
    model_path = "models/trojan_classifier.pkl"
    if os.path.exists(model_path):
        detector = TrojanDetector(model_path)
        assert detector.model is not None
        
def test_clean_file_prediction():
    model_path = "models/trojan_classifier.pkl"
    filepath = "examples/clean_alu.v"
    if os.path.exists(model_path) and os.path.exists(filepath):
        detector = TrojanDetector(model_path)
        is_trojan, prob, _ = detector.analyze_file(filepath)
        assert is_trojan == False
        assert prob < 0.5

def test_trojan_file_prediction():
    model_path = "models/trojan_classifier.pkl"
    filepath = "examples/trojan_alu.v"
    if os.path.exists(model_path) and os.path.exists(filepath):
        detector = TrojanDetector(model_path)
        is_trojan, prob, _ = detector.analyze_file(filepath)
        assert is_trojan == True
        assert prob >= 0.5
