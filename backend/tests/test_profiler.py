
import unittest
import pandas as pd

from backend.app.analytics.profiler import profile_dataset


class TestDatasetProfiler(unittest.TestCase):

    def setUp(self):

        self.df = pd.DataFrame({
            "order_id": [101, 102, 103, 104, 104],
            "category": [
                "Books",
                "Electronics",
                "Books",
                None,
                None
            ],
            "sales": [250, 500, 300, 200, 200]
        })

    def test_total_rows(self):

        result = profile_dataset(self.df)

        self.assertEqual(result["total_rows"], 5)

    def test_total_columns(self):

        result = profile_dataset(self.df)

        self.assertEqual(result["total_columns"], 3)

    def test_duplicate_detection(self):

        result = profile_dataset(self.df)

        self.assertEqual(result["duplicate_rows"], 1)

    def test_missing_values(self):

        result = profile_dataset(self.df)

        self.assertEqual(result["missing_cells"], 2)

    def test_numerical_statistics(self):

        result = profile_dataset(self.df)

        sales = next(
            col for col in result["columns"]
            if col["column_name"] == "sales"
        )

        self.assertEqual(
            sales["statistics"]["mean"], 290
        )


if __name__ == "__main__":
    unittest.main()
