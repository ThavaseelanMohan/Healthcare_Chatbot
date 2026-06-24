from app.services.ollama_service import generate_response

def generate_faqs(text):

    prompt = f"""
    Generate 10 FAQs from this healthcare document.

    Include:
    - symptoms
    - diagnosis
    - treatment
    - medications

    Document:
    {text}
    """

    return generate_response(prompt)