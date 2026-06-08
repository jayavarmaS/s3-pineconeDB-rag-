from services.bedrock_manager import llm


def generate_response(question, matches):

    context = "\n\n".join(
        match.metadata["text"]
        for match in matches
    )

    prompt = f"""
Answer ONLY from the context.

Context:
{context}

Question:
{question}
"""

    response = llm.invoke(prompt)

    return response.content