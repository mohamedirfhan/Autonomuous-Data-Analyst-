import pandas as pd
import plotly.express as px
import streamlit as st

def analyze_data(df: pd.DataFrame):
    """Performs quick analysis and returns stats, descriptive info, and correlations."""
    summary = {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "missing_values": int(df.isnull().sum().sum()),
        "numerical_columns": len(df.select_dtypes(include='number').columns),
        "categorical_columns": len(df.select_dtypes(exclude='number').columns)
    }

    # ✅ Compatibility fix for older pandas
    try:
        describe = df.describe(include='all', datetime_is_numeric=True).transpose()
    except TypeError:
        describe = df.describe(include='all').transpose()

    # Numeric-only correlations
    correlations = df.corr(numeric_only=True)

    return summary, describe, correlations


def plot_correlation_matrix(df: pd.DataFrame):
    """Displays an interactive correlation matrix using Plotly."""
    corr = df.corr(numeric_only=True)

    if corr.empty:
        st.warning("⚠️ No numeric columns available for correlation matrix.")
        return

    fig = px.imshow(
        corr,
        text_auto=True,
        color_continuous_scale="Oranges",
        title="📊 Interactive Correlation Matrix"
    )
    st.plotly_chart(fig, use_container_width=True)