# run_all.py: run every practice script and report pass or fail

import subprocess
import sys
from pathlib import Path

SCRIPTS = [
    "billbuddy_month1.py",
    "billbuddy_model.py",
    "numbers_practice.py",
    "growth.py",
    "lists_practice.py",
    "bb_growth_loop.py",
    "customer_schedule.py",      # creates billbuddy_base_schedule.csv
    "pandas_intro.py",           # needs that CSV, so it must run after customer_schedule.py
    "clean_data.py",
    "grouping_merging.py",
    "scenario_comparison.py",
]

passed, failed = [], []
for script in SCRIPTS:
    if not Path(script).exists():
        print(f"SKIPPED  {script} (file not found)")
        continue
    result = subprocess.run([sys.executable, script], capture_output=True, text=True)
    if result.returncode == 0:
        print(f"PASSED   {script}")
        passed.append(script)
    else:
        last_line = result.stderr.strip().splitlines()[-1] if result.stderr.strip() else "unknown error"
        print(f"FAILED   {script}: {last_line}")
        failed.append(script)

print(f"\n{len(passed)} passed, {len(failed)} failed")
