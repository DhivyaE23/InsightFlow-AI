
import pandas as pd


def profile_dataset(df: pd.DataFrame) -> dict:
    """
    Analyse a dataset and generate a structural
    and statistical profile.
    """

    total_rows, total_columns = df.shape

    total_cells = total_rows * total_columns
    missing_cells = int(df.isna().sum().sum())

    columns = []

    for column in df.columns:

        series = df[column]

        missing_count = int(series.isna().sum())

        # Detect column data type
        if pd.api.types.is_bool_dtype(series):
            data_type = "boolean"

        elif pd.api.types.is_numeric_dtype(series):
            data_type = "numeric"

        elif pd.api.types.is_datetime64_any_dtype(series):
            data_type = "datetime"

        else:
            data_type = "categorical"

        column_info = {
            "column_name": str(column),
            "data_type": data_type,
            "missing_values": missing_count,
            "missing_percentage": round(
                missing_count / total_rows * 100, 2
            ) if total_rows else 0,
            "unique_values": int(series.nunique()),
        }

        # Numerical analysis
        if data_type == "numeric":

            if series.notna().any():
                column_info["statistics"] = {
                    "minimum": float(series.min()),
                    "maximum": float(series.max()),
                    "mean": round(float(series.mean()), 2),
                    "median": float(series.median()),
                }

        # Categorical analysis
        elif data_type == "categorical":

            top_values = series.value_counts().head(5)

            column_info["top_values"] = [
                {
                    "value": str(value),
                    "count": int(count)
                }
                for value, count in top_values.items()
            ]

        columns.append(column_info)

    return {
        "total_rows": total_rows,
        "total_columns": total_columns,
        "duplicate_rows": int(df.duplicated().sum()),
        "missing_cells": missing_cells,
        "missing_percentage": round(
            missing_cells / total_cells * 100, 2
        ) if total_cells else 0,
        "columns": columns
    }
