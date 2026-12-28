"""Analyze student scores from a CSV file and save summaries and charts."""

import argparse
from pathlib import Path
from typing import Optional

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

SCORE_COLUMNS = ["math", "reading", "writing"]
REQUIRED_COLUMNS = ["student_id", "name", *SCORE_COLUMNS]
GRADE_ORDER = ["A", "B", "C", "D", "F", "Incomplete"]


def grade_score(score: Optional[float]) -> str:
    """Return a letter grade for a score, or Incomplete when no score exists."""
    if pd.isna(score):
        return "Incomplete"
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def load_data(csv_path: Path) -> pd.DataFrame:
    """Load and validate the CSV while preserving blank score cells."""
    data = pd.read_csv(csv_path)
    missing_columns = [column for column in REQUIRED_COLUMNS if column not in data.columns]
    if missing_columns:
        raise ValueError(f"CSV is missing required columns: {', '.join(missing_columns)}")
    if data.empty:
        raise ValueError("CSV contains no student records")

    for column in SCORE_COLUMNS:
        original = data[column]
        numeric = pd.to_numeric(original, errors="coerce")
        invalid = original.notna() & numeric.isna()
        if invalid.any():
            raise ValueError(f"Column '{column}' contains a non-numeric score")
        out_of_range = numeric.notna() & ~numeric.between(0, 100)
        if out_of_range.any():
            raise ValueError(f"Column '{column}' contains a score outside 0 to 100")
        data[column] = numeric

    return data


def analyze_data(data: pd.DataFrame) -> pd.DataFrame:
    """Add each student's mean score and grade to a copy of the input."""
    results = data.copy()
    results["average_score"] = results[SCORE_COLUMNS].mean(axis=1)
    results["grade"] = results["average_score"].apply(grade_score)
    return results


def create_charts(results: pd.DataFrame, output_path: Path) -> None:
    """Save subject, student-average, and grade-distribution charts."""
    subject_averages = results[SCORE_COLUMNS].mean()
    grade_counts = results["grade"].value_counts().reindex(GRADE_ORDER, fill_value=0)

    figure, axes = plt.subplots(1, 3, figsize=(15, 4.5))
    subject_averages.plot(kind="bar", color="#4C78A8", ax=axes[0])
    axes[0].set_title("Average score by subject")
    axes[0].set_ylabel("Average score")
    axes[0].set_ylim(0, 100)
    axes[0].tick_params(axis="x", rotation=25)

    student_averages = results["average_score"].dropna().to_numpy(dtype=float)
    axes[1].hist(student_averages, bins=np.arange(0, 111, 10), color="#72B7B2", edgecolor="white")
    axes[1].set_title("Student average scores")
    axes[1].set_xlabel("Average score")
    axes[1].set_ylabel("Number of students")
    axes[1].set_xlim(0, 100)

    grade_counts.plot(kind="bar", color="#F2CF5B", ax=axes[2])
    axes[2].set_title("Number of students by grade")
    axes[2].set_ylabel("Number of students")
    axes[2].tick_params(axis="x", rotation=25)

    figure.tight_layout()
    figure.savefig(output_path, dpi=150, bbox_inches="tight")
    plt.close(figure)


def create_summary(data: pd.DataFrame, results: pd.DataFrame) -> str:
    """Build a readable summary of the dataset and its performance patterns."""
    missing_by_column = data.isna().sum()
    subject_averages = data[SCORE_COLUMNS].mean()
    overall_average = results["average_score"].mean()
    completed_averages = results.dropna(subset=["average_score"])

    lines = [
        "STUDENT PERFORMANCE SUMMARY",
        "=" * 29,
        f"Student records: {len(data)}",
        f"Missing cells in the full dataset: {int(missing_by_column.sum())}",
        "Missing values by column:",
    ]
    lines.extend(f"  {column}: {int(count)}" for column, count in missing_by_column.items())
    lines.extend([
        "",
        f"Average of student averages: {overall_average:.2f}" if pd.notna(overall_average)
        else "Average of student averages: unavailable (no scores)",
        "Subject averages:",
    ])
    lines.extend(
        f"  {subject}: {average:.2f}" if pd.notna(average)
        else f"  {subject}: unavailable (no scores)"
        for subject, average in subject_averages.items()
    )

    if not completed_averages.empty:
        highest = completed_averages["average_score"].max()
        lowest = completed_averages["average_score"].min()
        top_names = ", ".join(completed_averages.loc[
            completed_averages["average_score"] == highest, "name"
        ].astype(str))
        lowest_names = ", ".join(completed_averages.loc[
            completed_averages["average_score"] == lowest, "name"
        ].astype(str))
        lines.extend([
            "",
            f"Highest student average: {top_names} ({highest:.2f})",
            f"Lowest student average: {lowest_names} ({lowest:.2f})",
            "Grade counts:",
        ])
        grade_counts = results["grade"].value_counts().reindex(GRADE_ORDER, fill_value=0)
        lines.extend(f"  {grade}: {count}" for grade, count in grade_counts.items())
    else:
        lines.extend(["", "No student has a score to calculate an average."])

    lines.extend([
        "",
        "Interpretation: These calculations describe this dataset only. Review missing",
        "values and context before drawing conclusions or making decisions about students.",
    ])
    return "\n".join(lines) + "\n"


def run_analysis(input_path: Path, output_dir: Path) -> None:
    """Run the complete analysis and write the requested result files."""
    data = load_data(input_path)
    results = analyze_data(data)
    output_dir.mkdir(parents=True, exist_ok=True)

    saved_results = results.copy()
    saved_results["average_score"] = saved_results["average_score"].round(2)
    saved_results.to_csv(output_dir / "student_results.csv", index=False)

    subject_averages = data[SCORE_COLUMNS].mean().rename("average_score")
    subject_averages.rename_axis("subject").reset_index().round(2).to_csv(
        output_dir / "subject_averages.csv", index=False
    )

    summary = create_summary(data, results)
    (output_dir / "summary.txt").write_text(summary, encoding="utf-8")
    create_charts(results, output_dir / "performance_charts.png")
    print(summary)
    print(f"\nFiles saved to: {output_dir.resolve()}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze student academic performance from a CSV file.")
    parser.add_argument("--input", type=Path, default=Path("student_scores.csv"), help="Path to the student CSV")
    parser.add_argument("--output-dir", type=Path, default=Path("outputs"), help="Folder for reports and charts")
    args = parser.parse_args()

    try:
        run_analysis(args.input, args.output_dir)
    except (FileNotFoundError, pd.errors.EmptyDataError, pd.errors.ParserError, ValueError) as error:
        parser.error(f"Could not analyze dataset: {error}")


if __name__ == "__main__":
    main()
