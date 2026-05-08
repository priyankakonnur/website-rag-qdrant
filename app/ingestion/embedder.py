import ollama


def generate_embedding(text, embedding_model):

    response = ollama.embeddings(
        model=embedding_model,
        prompt=text
    )

    return response["embedding"]