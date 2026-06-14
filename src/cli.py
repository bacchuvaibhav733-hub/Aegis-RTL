import argparse
import sys
import os
import json
from src.inference import TrojanDetector

def main():
    parser = argparse.ArgumentParser(description="Aegis-RTL: AI-Assisted Hardware Trojan Detection")
    parser.add_argument("target", help="Path to the Verilog file (.v) to analyze")
    parser.add_argument("--model", default="models/trojan_classifier.pkl", help="Path to trained model")
    parser.add_argument("--json", action="store_true", help="Output results in JSON format")

    args = parser.parse_args()

    if not os.path.exists(args.target):
        print(f"Error: Target file '{args.target}' does not exist.", file=sys.stderr)
        sys.exit(1)

    try:
        detector = TrojanDetector(args.model)
        is_trojan, probability, features = detector.analyze_file(args.target)
        
        if args.json:
            result = {
                "file": args.target,
                "is_trojan": is_trojan,
                "threat_score": round(probability * 100, 2),
                "features": features
            }
            print(json.dumps(result, indent=4))
        else:
            print(f"--- Aegis-RTL Analysis Report ---")
            print(f"Target File : {args.target}")
            print(f"Threat Score: {probability * 100:.2f}%")
            
            if is_trojan:
                print(f"Verdict     : [!] WARNING: Hardware Trojan Detected")
            else:
                print(f"Verdict     : [✓] CLEAN: No suspicious patterns found")
                
            print("\nExtracted Features:")
            for k, v in features.items():
                print(f"  - {k}: {v:.2f}" if isinstance(v, float) else f"  - {k}: {v}")

    except Exception as e:
        print(f"Error during analysis: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
