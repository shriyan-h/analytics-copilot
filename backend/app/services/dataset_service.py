from pathlib import Path

import pandas as pd


def get_dataset_summary(file_path: Path) -> dict:
    """
    Reads the uploaded CSV and returns basic dataset information.
    """

    df = pd.read_csv(file_path)

    return {
        "rows": len(df),
        "columns": len(df.columns),
        "column_names": df.columns.tolist(),
        "data_types": {
            column: str(dtype)
            for column, dtype in df.dtypes.items()
        },
        "missing_values": df.isnull().sum().to_dict(),
    }