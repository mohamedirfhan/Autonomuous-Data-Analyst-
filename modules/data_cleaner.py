import pandas as pd
import numpy as np

def clean_data(df: pd.DataFrame):
    """Cleans the dataset: handle missing values and fix data types."""
    df = df.copy()

    # Fill missing numeric values with mean
    num_cols = df.select_dtypes(include=[np.number]).columns
    for col in num_cols:
        df[col].fillna(df[col].mean(), inplace=True)

    # Fill missing categorical values with mode
    cat_cols = df.select_dtypes(exclude=[np.number]).columns
    for col in cat_cols:
        df[col].fillna(df[col].mode()[0] if not df[col].mode().empty else "Unknown", inplace=True)

    # Remove duplicates
    df.drop_duplicates(inplace=True)

    return df
