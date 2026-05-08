from app.ingestion.embedder import generate_embedding


def retrieve_chunks(
    query,
    qdrant_manager,
    collection_name,
    embedding_model,
    top_k
):

    query_embedding = generate_embedding(
        query,
        embedding_model
    )

    results = qdrant_manager.search(
        collection_name,
        query_embedding,
        top_k
    )

    retrieved_chunks = []

    # for result in results:

    #     retrieved_chunks.append(
    #         result.payload["text"]
    #     )

    # return retrieved_chunks
    print("\n===== TOP RETRIEVED CHUNKS =====\n")
    for index, result in enumerate(results):

        chunk = result.payload["text"]

        retrieved_chunks.append(chunk)

        print(f"\n--- Chunk {index+1} ---\n")

        print(chunk[:500])  # print first 500 chars

        print("\n----------------------")

    return retrieved_chunks