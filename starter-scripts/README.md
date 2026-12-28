# Starter Scripts

A collection of small Python scripts for practicing data work, automation, and interview prep inside an isolated virtual environment.

## 01_Pandas_Summary 

## Project Structure

- `scripts/` — Individual scripts to run in the .venv 
- `data/` — Sample input files (like CSV logs)
- `docs/` — Notes and reference terms (like `glossary.md`)
- `requirements.txt` — Python packages needed to run the scripts

## Quick Start (Running Scripts)

From the outer project root where `.venv` lives:

```bash
source .venv/bin/activate
python -m pip install -r starter-scripts/requirements.txt
python starter-scripts/scripts/01_pandas_summary.p
```

## What I Learned

- **Where `.gitignore` goes matters:** If your `.venv` folder is at the top level of your repo, your `.gitignore` file needs to be there too. Otherwise, Git tries to track thousands of extra files.
- **Greyed-out files are a good sign:** Seeing `.venv` dimmed in VS Code just means Git is ignoring it like it should—Python can still use it normally.
- **Terminal vs. VS Code:** Just because VS Code shows a warning (like `reportMissingModuleSource` on `import pandas as pd`) doesn't always mean your code is broken. If it runs in your terminal with `.venv` active, you just need to tell VS Code to use that same `.venv` Python.
- **Installing packages safely:** Turn on your `.venv` first (`source .venv/bin/activate`) before running `pip install`, so packages stay inside your project instead of going to your global Mac Python.
- **Getting unstuck in the terminal:** Press `q` to exit Git viewers, to leave the Python prompt.