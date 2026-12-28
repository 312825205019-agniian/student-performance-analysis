import tempfile
import unittest
from pathlib import Path

import pandas as pd

from analyze import analyze_data, grade_score, load_data


class GradeScoreTests(unittest.TestCase):
    def test_grade_boundaries(self):
        cases = {
            100: "A",
            90: "A",
            89.99: "B",
            80: "B",
            79.99: "C",
            70: "C",
            69.99: "D",
            60: "D",
            59.99: "F",
            None: "Incomplete",
        }
        for score, expected in cases.items():
            with self.subTest(score=score):
                self.assertEqual(grade_score(score), expected)


class DataAnalysisTests(unittest.TestCase):
    def test_load_preserves_missing_scores_and_average_uses_available_scores(self):
        contents = "student_id,name,math,reading,writing\nS001,Ava,80,,100\n"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "scores.csv"
            path.write_text(contents, encoding="utf-8")
            data = load_data(path)

        self.assertTrue(pd.isna(data.loc[0, "reading"]))
        results = analyze_data(data)
        self.assertEqual(results.loc[0, "average_score"], 90)
        self.assertEqual(results.loc[0, "grade"], "A")

    def test_rejects_scores_outside_valid_range(self):
        contents = "student_id,name,math,reading,writing\nS001,Ava,101,80,90\n"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "scores.csv"
            path.write_text(contents, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "outside 0 to 100"):
                load_data(path)

    def test_marks_student_with_no_scores_incomplete(self):
        data = pd.DataFrame({
            "student_id": ["S001"],
            "name": ["Ava"],
            "math": [float("nan")],
            "reading": [float("nan")],
            "writing": [float("nan")],
        })
        results = analyze_data(data)
        self.assertTrue(pd.isna(results.loc[0, "average_score"]))
        self.assertEqual(results.loc[0, "grade"], "Incomplete")


if __name__ == "__main__":
    unittest.main()
