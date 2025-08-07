import openai

openai.api_key = "YOUR_API_KEY_HERE"  # <--- Yahan apna OpenAI API key daalna

def generate_summary_from_data(df):
    table_text = df.to_string(index=False)

    prompt = f"""
    You are a business analyst. Summarize the key insights, trends, and recommendations from this financial data:

    {table_text}
    """

    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )

    return response['choices'][0]['message']['content']
