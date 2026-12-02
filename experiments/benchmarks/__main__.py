"""Permite ejecutar `python -m experiments.benchmarks` directamente."""
import json
from experiments.benchmarks import ScientificBenchmarkSuite

if __name__ == "__main__":
    rep = ScientificBenchmarkSuite.run_full_scientific_suite()
    print(json.dumps({"benchmarks_passed": rep["benchmarks_passed"], "benchmarks_total": rep["benchmarks_total"], "all_passed": rep["all_passed"]}, indent=2))
