# Study Session Tracker

## Project Description
A Python-based Study Session Tracker that stores study records
in a CSV file and analyzes study time using NumPy and Pandas.
It also generates charts using Matplotlib.

## Features
1. Add study sessions.
2. Display saved sessions.
3. Analyze total, average and longest study time.
4. Calculate study time by subject and day.
5. Generate subject-wise bar chart.
6. Generate daily study line chart.
7. Handle invalid input and missing CSV files.

## Technologies Used
- Python
- NumPy
- Pandas
- Matplotlib
- CSV

## How to Run

Activate the virtual environment:

    source venv/bin/activate

Run the program:

    python3 main.py

## Sample CSV Records

| Subject | Day | Minutes |
|---|---|---:|
| python | 2026-12-07 | 60 |
| Mathematics | 2026-12-07 | 45 |
| python | 2026-12-06 | 90 |

## Test Results
- Valid study session: Passed
- Invalid minutes input: Passed
- Missing CSV file: Passed
- Chart generation: Passed

## Chart Observations
1. Python has 150 study minutes, more than Mathematics (45 minutes).
2. Study time increased from 90 minutes on 6 December
   to 105 minutes on 7 December.

## Output Files
- subject_chart.png
- daily_chart.png
- study_log.csv
