from app.pipeline.ingest_pipeline import run_ingestion
from app.pipeline.rag_pipeline import run_rag


if __name__ == "__main__":

    print("\n===== WEBSITE INGESTION STARTED =====\n")

    run_ingestion()

    print("\n===== RAG SYSTEM READY =====\n")

    while True:

        query = input("\nAsk Question: ")

        if query.lower() == "exit":
            break

        answer = run_rag(query)

        print("\nAnswer:\n")
        print(answer)