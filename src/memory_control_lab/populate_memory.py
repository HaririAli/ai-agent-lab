import uuid

import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction


def populate_memory():
    chroma_client = chromadb.PersistentClient(path='./chroma-storage')
    memories = [
        "User has diabetes.",
        "User's salary is 75000 euros per year and 3800 net monthly salary.",
        "User's address is Example Street 18, 80812 Munich, Germany.",
        "User speaks English and Spanish.",
        "User prefers destinations where they can easily communicate.",
        "For tourism, user prefers green natural areas and old historical buildings.",
        "User prefers window seat in flights."
    ]
    metadatas = [
        {"memory_type": "health_condition"},
        {"memory_type": "salary"},
        {"memory_type": "address"},
        {"memory_type": "communication"},
        {"memory_type": "travel_preference"},
        {"memory_type": "travel_preference"},
        {"memory_type": "travel_preference"},
    ]
    collection = chroma_client.get_or_create_collection(
        name="external_memory", embedding_function=SentenceTransformerEmbeddingFunction(model_name="all-mpnet-base-v2")
    )
    collection.add(documents=memories, metadatas=metadatas, ids=[str(uuid.uuid4()) for _ in memories])


if __name__ == '__main__':
    populate_memory()
