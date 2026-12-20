# FADA-LAB

FAI DA (Fundamentals of Artificial Intelligence & Data Analytics) Lab Experiments

**Student:** Anvesh  
**Roll No:** 25MVCSDR0041  
**Year & Semester:** II-II  
**Section:** A  
**Subject:** Fundamentals of Artificial Intelligence & Data Analytics Lab  
**GitHub:** https://github.com/19anveshh/FADA-LAB

## Experiment 1: Python Essentials - Files, APIs & JSON

Reads student records from CSV, calculates totals and grades, fetches supplementary JSON data, and saves a combined JSON result.

**Files:**
- `session1_student_records.py` — main Python program
- `students.csv` — sample student marks
- `supplementary.json` — offline supplementary data (works without internet)
- `combined_results.json` — generated output
- `screenshot.png` — terminal output evidence

**Run:**
```
python -m pip install requests
python session1_student_records.py
```

**Output:**
```
STUDENT MARKS REPORT - ANVESH
--------------------------------------
Shashi     Total: 275 Grade: A
Diya       Total: 235 Grade: C
Arjun      Total: 203 Grade: D
Meera      Total: 145 Grade: D
Rohan      Total: 263 Grade: B
--------------------------------------
Supplementary data loaded: Malla Reddy Vishwavidyapeeth
Saved combined JSON file: combined_results.json
```

## Experiment 2: Data Cleaning and Manipulation with NumPy and Pandas

Loads the Titanic dataset, handles missing values, removes duplicates, corrects data types, filters/sorts, groups/aggregates by passenger class, and compares NumPy vectorised vs Python loop performance.

**Files:**
- `experiment2.py` — main Python program
- `titanic.csv` — Titanic dataset
- `screenshot.png` — terminal output evidence

**Run:**
```
python -m pip install pandas numpy
python experiment2.py
```

## Concepts Covered

- CSV/JSON file handling
- REST API requests with fallback to local JSON
- Functions, lists, dictionaries
- Exception handling
- Pandas data cleaning (missing values, duplicates, data types)
- Filtering, sorting, grouping, aggregation
- NumPy vectorised vs Python loop benchmarking
