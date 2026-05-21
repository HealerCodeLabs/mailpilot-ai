import os
import openai

# Load OpenAI API key from environment variable
openai.api_key = os.getenv("OPENAI_API_KEY")

LLM_MODEL = os.getenv("LLM_MODEL")

def summarize_email(text: str) -> str:
    """Generate a short 2-3 sentence summary of an email."""
    if not text:
        return "No content to summarize."

    response = openai.ChatCompletion.create(
        model=LLM_MODEL,
        messages=[
            {"role": "system", "content": "You are an email assistant."},
            {"role": "user", "content": f"Summarize this email in 2-3 sentences:\n\n{text}"}
        ],
        temperature=0.3,
        max_tokens=200
    )
    summary = response.choices[0].message["content"]
    return summary.strip()