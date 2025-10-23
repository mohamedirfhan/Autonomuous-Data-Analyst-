import openai
import os

def generate_ai_report(df_summary, df_description, openai_api_key):
    """Generate a natural language summary using OpenAI."""
    openai.api_key = openai_api_key

    prompt = f"""
    You are a data analyst. Here is the summary of a dataset:
    {df_summary}

    And here are some statistics:
    {df_description.head(5).to_string()}

    Write a concise report with key insights, trends, and any correlations found.
    """

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are an expert data analyst."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=300
        )
        return response.choices[0].message["content"].strip()
    except Exception as e:
        return f"⚠️ AI summary generation failed: {e}"