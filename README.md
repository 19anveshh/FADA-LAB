# FADA-LAB

FAI DA (Fundamentals of Artificial Intelligence & Data Analytics) Lab Experiments

**Student:** Anvesh  
**Roll No:** 25MVCSDR0041  
**Year & Semester:** II-II  
**Section:** A  
**Subject:** Fundamentals of Artificial Intelligence & Data Analytics Lab  
**GitHub:** https://github.com/19anveshh/FADA-LAB

## Experiment 1: Python Essentials - Files, APIs & JSON

Reads student records from CSV, calculates totals and grades, fetches supplementary data from JSONPlaceholder API, and saves combined results.

**Files:**
- `exp1_files_api_json.py` — main Python program
- `students.csv` — sample student marks (5 subjects)
- `sample_posts.json` — offline supplementary data
- `combined_result.json` — generated output
- `screenshot.png` — terminal output evidence
- `output_table.png` — terminal table output screenshot
- `output_json.png` — combined JSON output screenshot

**Run:**
```
python -m pip install requests
python exp1_files_api_json.py
```

## Experiment 2: Data Cleaning with NumPy and Pandas

Loads the Titanic dataset, handles missing values, removes duplicates, corrects data types, filters/sorts, groups by survival, and compares NumPy vectorised vs Python loop performance.

**Files:**
- `exp2_numpy_pandas.py` — main Python program
- `titanic.csv` — Titanic dataset (891 rows)
- `screenshot.png` — terminal output evidence
- `output_part1.png` — terminal output screenshot (part 1)
- `output_part2.png` — terminal output screenshot (part 2)

**Run:**
```
python -m pip install pandas numpy
python exp2_numpy_pandas.py
```

## Concepts Covered

- CSV/JSON file handling
- REST API requests with offline fallback
- Grade calculation (O, A+, A, B, C, D, F)
- Pandas data cleaning
- NumPy vectorised vs Python loop benchmarking
