from app.services.ollama_service import generate_response

def generate_summary(text):

    prompt = f"""
    Summarize this healthcare document.

    Include:
    - diagnosis
    - medications
    - findings
    - recommendations

    Document:
    {text}
    """

    return generate_response(prompt)