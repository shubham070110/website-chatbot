import openai
import numpy as np
from embeddings import model

def answer_question(question, index, metadata, chat_history):
    q_embedding = model.encode([question])
    distances, indices = index.search(np.array(q_embedding), k=3)

    if len(indices[0]) == 0:
        return "The answer is not available on the provided website."

    context = ""
    for idx in indices[0]:
        context += metadata[idx]["text"] + "\n"

    prompt = f"""
Answer the question using ONLY the context below.
If the answer is not present, reply exactly:
"The answer is not available on the provided website."

Context:
{context}

Conversation History:
{chat_history}

Question:
{question}
"""

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content.strip()
