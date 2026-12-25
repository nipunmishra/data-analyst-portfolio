"""Execute every project and its unit tests from the repository root."""
import os
from pathlib import Path
import subprocess
import sys
HERE=Path(__file__).resolve().parent
PROJECTS={
"meter-reconciliation":["reconcile.py","visualize.py"],
"sales-performance-dashboard":["run.py","visualize.py"],
"financial-reporting-automation":["reconcile.py","visualize.py"],
"customer-churn-prediction":["generate_data.py","run.py"],
"supply-chain-optimization":["generate_data.py","run.py"],
}
def main():
    for name,scripts in PROJECTS.items():
        print(f"\n=== {name} ===",flush=True)
        for script in scripts:
            subprocess.run([sys.executable,script],cwd=HERE/name,check=True)
        subprocess.run([sys.executable,"-m","unittest","discover","-s","tests","-v"],cwd=HERE/name,check=True)
    print("\nAll portfolio projects and tests completed successfully.")
if __name__=="__main__":main()
