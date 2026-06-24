from app.rag.vectorstore import load_vectorstore
from app.services.ollama_service import generate_response

def ask_question(question):

    vectorstore = load_vectorstore()

    docs = vectorstore.similarity_search(
        question,
        k=4
    )

    context = "\n".join([
        d.page_content for d in docs
    ])

    citations = []

    for d in docs:

        citations.append({
            "page": d.metadata["page"],
            "source": d.metadata["source"]
        })

    prompt = f"""
    You are a healthcare document assistant.

    Answer ONLY from the context below.

    Context:
    {context}

    Question:
    {question}

    Give concise medical-safe answers.
    """

    answer = generate_response(prompt)

    return {
        "answer": answer,
        "citations": citations
    }