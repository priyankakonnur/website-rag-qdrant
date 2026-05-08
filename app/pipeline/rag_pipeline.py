from app.utils.config_loader import load_config

from app.database.qdrant_manager import QdrantManager

from app.retrieval.retriever import retrieve_chunks

from app.llm.generator import generate_answer


def run_rag(query):

    config = load_config()

    collection_name = config["qdrant"]["collection_name"]

    embedding_model = config["ollama"]["embedding_model"]

    llm_model = config["ollama"]["llm_model"]

    top_k = config["retrieval"]["top_k"]

    qdrant = QdrantManager(
        host=config["qdrant"]["host"],
        port=config["qdrant"]["port"]
    )

    # Retrieve relevant chunks
    chunks = retrieve_chunks(
        query,
        qdrant,
        collection_name,
        embedding_model,
        top_k
    )

    context = "\n".join(chunks)

    # Generate answer
    answer = generate_answer(
        query,
        context,
        llm_model
    )

    return answer