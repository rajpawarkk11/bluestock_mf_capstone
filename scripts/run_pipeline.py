"""
Master execution script for Bluestock MF Capstone Project.
"""

import subprocess
import sys

print("=" * 60)
print("BLUESTOCK MF CAPSTONE - MASTER PIPELINE")
print("=" * 60)

scripts = [
    "scripts/etl_pipeline.py",
    "scripts/amfi_validation.py"
]

for script in scripts:
    print(f"\nRunning: {script}")
    subprocess.run([sys.executable, script])

print("\n" + "=" * 60)
print("PIPELINE EXECUTION COMPLETED")
print("=" * 60)

