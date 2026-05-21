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

def classify_email(text: str) -> dict:
    """
    Returns a dictionary: {"category": "Finance", "confidence": "High"} 
    Categories: Finance, Meeting, Client, Personal, Other
    """
    if not text:
        return {"category": "Other", "confidence": "Low"}

    prompt = f"""
    Read this email and classify it into one of these categories:
    Finance, Meeting, Client, Personal, Other.
    Return only a JSON object like:
    {{ "category": "<category>", "confidence": "<High/Medium/Low>" }}
    
    Email:
    {text}
    """

    response = openai.ChatCompletion.create(
        model=LLM_MODEL,
        messages=[{"role": "system", "content": "You are an email assistant."},
                  {"role": "user", "content": prompt}],
        temperature=0
    )
    classification_text = response.choices[0].message["content"].strip()
    
    # Parse JSON safely
    import json
    try:
        classification = json.loads(classification_text)
    except:
        classification = {"category": "Other", "confidence": "Low"}
    
    return classification

def generate_reply_draft(email_subject: str, email_body: str) -> str:
    """Generate a polite and concise reply draft to the given email."""
    text = f"Subject: {email_subject}\n\n{email_body}"
    response = openai.ChatCompletion.create(
        model=LLM_MODEL,
        messages=[
            {"role": "system", "content": "You are a helpful email assistant."},
            {"role": "user", "content": f"Generate a polite and concise reply draft for this email:\n\n{text}"}
        ],
        temperature=0.4,
        max_tokens=300
    )
    draft = response.choices[0].message["content"]
    return draft.strip()