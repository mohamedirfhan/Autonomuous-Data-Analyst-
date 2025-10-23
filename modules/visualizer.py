import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import streamlit as st

def visualize_data(df):
    st.subheader("📊 Visualizations")

    # 1. Numeric column distributions
    numeric_cols = df.select_dtypes(include='number').columns
    if len(numeric_cols) > 0:
        st.write("### Numeric Distributions")
        for col in numeric_cols[:3]:
            fig = px.histogram(df, x=col, nbins=30, title=f"Distribution of {col}")
            st.plotly_chart(fig, use_container_width=True)

    # 2. Correlation heatmap
    if len(numeric_cols) > 1:
        st.write("### Correlation Heatmap")
        fig, ax = plt.subplots()
        sns.heatmap(df[numeric_cols].corr(), annot=True, cmap="coolwarm", ax=ax)
        st.pyplot(fig)

    # 3. Category vs Numeric bar plot
    cat_cols = df.select_dtypes(exclude='number').columns
    if len(cat_cols) > 0 and len(numeric_cols) > 0:
        st.write("### Category vs Numeric Feature")
        fig = px.bar(df, x=cat_cols[0], y=numeric_cols[0], title=f"{numeric_cols[0]} by {cat_cols[0]}")
        st.plotly_chart(fig, use_container_width=True)
