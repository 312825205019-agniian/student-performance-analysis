# Student Performance Data Analysis

A small, beginner-friendly Python project that reads student scores from a CSV file, checks for missing values, calculates averages and letter grades, and creates a few simple charts.

This is an original implementation for practicing data analysis with **Python, NumPy, Pandas, and Matplotlib**. The included CSV is a fictional example dataset; it does not contain real student information.

## What the project does

- Loads a student score CSV file.
- Reports missing values rather than silently filling them in.
- Calculates each student's average using the scores that are present.
- Assigns a letter grade: A (90+), B (80–89.99), C (70–79.99), D (60–69.99), or F (below 60). A student with no scores is marked `Incomplete`.
- Summarizes subject averages, grade counts, and the highest- and lowest-scoring students.
- Saves a CSV of student results, a text summary, and charts to an output folder.

## Project files

```text
.
├── analyze.py
├── student_scores.csv
├── requirements.txt
├── tests/
│   └── test_analyze.py
└── docs/
    └── FINAL_SUBMISSION.md
```

## Run it

Use Python 3.10 or later. From the project folder, install the packages and run the example:

```bash
python -m pip install -r requirements.txt
python analyze.py --input student_scores.csv --output-dir outputs
```

You can also use your own CSV file:

```bash
python analyze.py --input path/to/my_scores.csv --output-dir outputs
```

The input needs these columns: `student_id`, `name`, `math`, `reading`, and `writing`. Score cells may be blank, and nonblank scores must be numbers from 0 to 100. You can rename the subject columns in `analyze.py` if your dataset uses different subjects.

The `outputs/` folder will contain:

- `student_results.csv` — original data, student averages, and grades.
- `subject_averages.csv` — average score for each subject.
- `summary.txt` — plain-language findings and missing-value counts.
- `performance_charts.png` — subject averages, student average distribution, and grade counts.

Run the focused tests with:

```bash
python -m unittest discover -s tests -v
```

## Example dataset findings

The included example has 12 students and 2 blank score cells. Both missing values are retained as missing; averages are calculated from each student's available scores. The class average of student averages is **77.71**. The subject averages are **74.64 in math**, **77.36 in reading**, and **79.25 in writing**. Writing is the strongest subject by average in this small example.

Mia has the highest individual average (**94.33**). James has the lowest (**52.67**), so this sample suggests that some students may benefit from additional support. These figures describe only the fictional sample and should not be used to make real decisions about students.

## Notes

This is a simple learning project, not a student information system. It does not predict future grades or make decisions about students. For real student data, remove identifying details, follow your school's privacy rules, and share results only with people who are authorized to see them.