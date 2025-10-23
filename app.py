import streamlit as st
import pandas as pd
from modules.data_cleaner import clean_data
from modules.data_analyzer import analyze_data
from modules.visualizer import visualize_data
from modules.report_generator import generate_ai_report
import os

st.set_page_config(page_title="Autonomous Data Analyst Agent", layout="wide")
st.title("🤖 Autonomous Data Analyst Agent")

st.markdown("Upload your dataset below, and the AI will automatically clean, analyze, visualize, and summarize it.")

uploaded_file = st.file_uploader("📂 Upload CSV or Excel file", type=["csv", "xlsx"])

if uploaded_file:
    # Read data
    try:
        if uploaded_file.name.endswith('.csv'):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)
        st.success("✅ Data uploaded successfully!")
    except Exception as e:
        st.error(f"Error reading file: {e}")
        st.stop()

    # Show preview
    st.write("### 🧾 Data Preview", df.head())

    # Clean data
    df = clean_data(df)

    # Analyze
    summary, describe, corr = analyze_data(df)
    st.write("### 📋 Dataset Summary")
    st.json(summary)

    st.write("### 📈 Statistical Overview")
    st.dataframe(describe)

    # Visualize
    visualize_data(df)

    # AI Summary
    st.write("### 🧠 AI Insights Generator")
    openai_key = st.text_input("Enter your OpenAI API key (optional)", type="password")
    if openai_key:
        report = generate_ai_report(summary, describe, openai_key)
        st.write("#### 🤖 AI Summary Report:")
        st.info(report)

        # Save to file
        os.makedirs("outputs", exist_ok=True)
        with open("outputs/analysis_report.txt", "w", encoding="utf-8") as f:
            f.write(report)
        st.success("✅ Report saved in 'outputs/analysis_report.txt'")