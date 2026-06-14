import os
import re


class RTLFeatureExtractor:
    """
    Extracts structural and semantic features from Verilog HDL source code.
    These features represent potential hardware trojan indicators based on
    code complexity, rare control structures, and state element counts.
    """

    def __init__(self):
        # Feature initialization
        self.features: dict[str, float] = {
            "num_always_blocks": 0,
            "num_assign_statements": 0,
            "num_conditional_branches": 0,
            "num_nets": 0,
            "num_inputs": 0,
            "num_outputs": 0,
            "suspicious_constant_checks": 0,
            "nested_depth_max": 0,
        }

    def _clean_code(self, code: str) -> str:
        """Removes comments and normalizes whitespace."""
        # Remove block comments
        code = re.sub(r"/\*.*?\*/", "", code, flags=re.DOTALL)
        # Remove line comments
        code = re.sub(r"//.*", "", code)
        return code

    def extract_features(self, filepath: str) -> dict[str, float]:
        """Parses a Verilog file and extracts static ML features."""
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Verilog file not found: {filepath}")

        with open(filepath, encoding="utf-8") as f:
            raw_code = f.read()

        clean_code = self._clean_code(raw_code)

        # 1. Structural Counts
        self.features["num_always_blocks"] = len(re.findall(r"\balways\b", clean_code))
        self.features["num_assign_statements"] = len(re.findall(r"\bassign\b", clean_code))
        self.features["num_inputs"] = len(re.findall(r"\binput\b", clean_code))
        self.features["num_outputs"] = len(re.findall(r"\boutput\b", clean_code))
        self.features["num_nets"] = len(re.findall(r"\bwire\b|\breg\b", clean_code))

        # 2. Control Flow Complexity (Trojans often hide in complex control paths)
        self.features["num_conditional_branches"] = len(re.findall(r"\bif\b|\bcase\b", clean_code))

        # 3. Suspicious Indicators (e.g., matching large undocumented constants - typical of triggers)
        # We ignore common constants like 0, 1, and all-ones for specific widths
        suspicious_matches = re.findall(r"==\s*\d+'[bhd][2-9a-fA-F][0-9a-fA-F_]*", clean_code)
        self.features["suspicious_constant_checks"] = len(suspicious_matches)

        # 4. Synthesize derived features
        total_io = self.features["num_inputs"] + self.features["num_outputs"]
        if total_io > 0:
            self.features["nets_per_io"] = self.features["num_nets"] / total_io
        else:
            self.features["nets_per_io"] = 0.0

        return self.features


if __name__ == "__main__":
    # Test execution
    pass
