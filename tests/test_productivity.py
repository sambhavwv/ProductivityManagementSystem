import unittest
import pandas as pd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.analytics import (
    load_data,
    analyze_categories,
    analyze_priorities
)


class TestProductivitySystem(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.df = load_data()

    def test_dataset_not_empty(self):
        self.assertGreater(len(self.df), 0)

    def test_dataset_has_201_records(self):
        self.assertEqual(len(self.df), 201)

    def test_required_columns_exist(self):
        required = [
            "Task_ID", "Task_Name", "Category",
            "Priority", "Status", "Hours_Spent", "Date"
        ]
        for column in required:
            self.assertIn(column, self.df.columns)

    def test_no_missing_values(self):
        self.assertFalse(self.df.isnull().any().any())

    def test_task_ids_are_unique(self):
        self.assertEqual(
            self.df["Task_ID"].nunique(),
            len(self.df)
        )

    def test_valid_categories(self):
        valid = ["Study", "Personal", "Work", "Health"]
        self.assertTrue(self.df["Category"].isin(valid).all())

    def test_valid_priorities(self):
        valid = ["Low", "Medium", "High"]
        self.assertTrue(self.df["Priority"].isin(valid).all())

    def test_valid_statuses(self):
        valid = ["Completed", "Pending", "In Progress"]
        self.assertTrue(self.df["Status"].isin(valid).all())

    def test_positive_hours(self):
        self.assertTrue((self.df["Hours_Spent"] > 0).all())

    def test_category_analysis(self):
        result = analyze_categories(self.df)
        self.assertEqual(len(result), 4)

    def test_priority_analysis(self):
        result = analyze_priorities(self.df)
        self.assertEqual(len(result), 3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
