import ollama


def generate_answer(
    query,
    context,
    llm_model
):

    prompt = f"""
    You are a helpful AI assistant.

    Answer ONLY from the provided context.

    Context:
    {context}

    Question:
    {query}
    """

    response = ollama.generate(
        model=llm_model,
        prompt=prompt
    )

    return response["response"]