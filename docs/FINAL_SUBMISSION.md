# Final Project Submission: Student Performance Data Analysis

## Project overview

For this project, I built a small Python application that analyzes student scores stored in a CSV file. It checks for missing values, calculates each student's average and letter grade, compares average scores across subjects, and creates charts to make the results easier to understand.

The project uses NumPy, Pandas, and Matplotlib. The included data is fictional and is only meant to demonstrate how the program works.

## How to run the project

1. Install Python 3.10 or later.
2. Install the project packages with `python -m pip install -r requirements.txt`.
3. Run `python analyze.py --input student_scores.csv --output-dir outputs`.
4. Open the output folder to view the result CSV files, written summary, and chart image.

The program also accepts another CSV with the columns `student_id`, `name`, `math`, `reading`, and `writing`. Blank score cells are allowed. Scores must be numbers between 0 and 100.

## Findings from the sample data

The sample contains 12 students and two blank score cells. I kept those values missing instead of guessing replacements; each student's average uses the scores available for that student. The average of the student averages is **77.71**. The subject averages are **74.64 for math**, **77.36 for reading**, and **79.25 for writing**, making writing the strongest subject by average in this example.

Mia has the highest average at **94.33**, while James has the lowest at **52.67**. This points to a possible learning-support need in the sample, but grades alone do not explain why a student scored a certain way. These are fictional results and should not be used to evaluate real students.

## What I learned

This project gave me practice loading and checking tabular data, working with missing values, using a clear grading rule, and presenting results with charts. It also helped me see why it is important to explain what an average means and avoid treating a small dataset as the whole story.

## Project links

- GitHub repository: https://github.com/312825205019-agniian/student-performance-analysis
- LinkedIn post: Add the link after publishing the post from your LinkedIn account.

## LinkedIn post draft

I completed a beginner Python project to explore student academic performance using Pandas, NumPy, and Matplotlib. The program reads scores from a CSV file, checks missing values, calculates averages and letter grades, and creates charts to summarize the results.

Working on this project helped me practice data cleaning and visualization, and reminded me that data should be interpreted with care. The example dataset is fictional and is for learning purposes only.

Project: https://github.com/312825205019-agniian/student-performance-analysis

#Python #DataAnalysis #Pandas #NumPy #Matplotlib #LearningByDoing
