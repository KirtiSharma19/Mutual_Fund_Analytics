import os
import subprocess

# Explicitly using your active virtual environment python path
venv_python = os.path.join(".venv", "Scripts", "python.exe")

# Fallback check if your venv folder name is just 'venv' instead of '.venv'
if not os.path.exists(venv_python):
    venv_python = os.path.join("venv", "Scripts", "python.exe")

# List of all script file paths to execute sequentially
scripts = [
    "scripts/data_ingestion.py",
    "scripts/clean_fund_master.py",
    "scripts/clean_nav_history.py",
    "scripts/clean_scheme_performance.py",
    "scripts/clean_investor_transactions.py",
    "scripts/load_sqlite.py"
]

for script in scripts:
    print(f"Running {script}...")
    # Forcing execution inside the exact venv python bundle
    subprocess.run([venv_python, script], check=True)

print("\nProject pipeline completed successfully.")