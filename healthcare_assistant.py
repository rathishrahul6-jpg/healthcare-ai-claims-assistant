
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

def ask_healthcare_assistant(
    question, model, embeddings, chunks, client
):
    question_embedding = model.encode([question])

    similarity_scores = cosine_similarity(
        question_embedding, embeddings
    )

    top_indices = np.argsort(
        similarity_scores[0]
    )[-3:][::-1]

    retrieved_chunks = [chunks[i] for i in top_indices]
    retrieved_context = "\n\n".join(retrieved_chunks)

    prompt = f"""
    You are a healthcare claims policy assistant.
    Answer using only the policy information.
    Do not invent information.

    Policy information:
    {retrieved_context}

    User question:
    {question}

    Give one clear and concise answer.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
