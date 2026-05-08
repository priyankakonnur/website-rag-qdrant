from app.utils.config_loader import load_config

from app.ingestion.scraper import scrape_website
from app.ingestion.cleaner import clean_text
from app.ingestion.chunker import chunk_text
from app.ingestion.embedder import generate_embedding

from app.database.qdrant_manager import QdrantManager


def run_ingestion():

    config = load_config()

    # Load Config
    url = config["website"]["url"]

    chunk_size = config["chunking"]["chunk_size"]
    chunk_overlap = config["chunking"]["chunk_overlap"]

    embedding_model = config["ollama"]["embedding_model"]

    collection_name = config["qdrant"]["collection_name"]

    # Scrape
    print("Scraping website...")
    raw_text = scrape_website(url)

    # Clean
    print("Cleaning text...")
    cleaned_text = clean_text(raw_text)

    # Chunk
    print("Chunking text...")
    chunks = chunk_text(
        cleaned_text,
        chunk_size,
        chunk_overlap
    )

    print(f"Total Chunks: {len(chunks)}")

    # Generate embeddings
    print("Generating embeddings...")

    embeddings = []

    for chunk in chunks:

        embedding = generate_embedding(
            chunk,
            embedding_model
        )

        embeddings.append(embedding)

    # Qdrant
    qdrant = QdrantManager(
        host=config["qdrant"]["host"],
        port=config["qdrant"]["port"]
    )

    qdrant.create_collection(collection_name)

    qdrant.insert_data(
        collection_name,
        chunks,
        embeddings
    )

    print("Data inserted into Qdrant successfully!")