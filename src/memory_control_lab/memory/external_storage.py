import typing
import uuid

import chromadb
import chromadb.errors
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

from crewai.memory.storage.interface import Storage as CrewAiStorage


class ExternalMemoryStorage(CrewAiStorage):
    COLLECTION_NAME = "external_memory"

    def __init__(self):
        self.chroma_client = chromadb.PersistentClient(path="./chroma-storage")
        self.collection = self.chroma_client.get_or_create_collection(
            name=self.COLLECTION_NAME,
            embedding_function=SentenceTransformerEmbeddingFunction(model_name='all-mpnet-base-v2')
        )

    def save(self, value: typing.Any, metadata: typing.Dict[str, typing.Any]) -> None:
        self.collection.add(documents=value, metadatas=metadata, ids=str(uuid.uuid4()))

    def search(
        self, query: str, limit: int, score_threshold: float
    ) -> typing.Dict[str, typing.Any] | typing.List[typing.Any]:
        query_result = self.collection.query(query_texts=query)
        documents = query_result['documents'][0]
        distances = query_result['distances'][0]
        metadatas = query_result['metadatas'][0]
        memories = []
        for i in range(0, len(documents)):
            if distances[i] >= score_threshold:
                memories.append({'memory': documents[i], 'metadata': metadatas[i]})
        return memories[:limit] if limit else memories

    def reset(self) -> None:
        self.chroma_client.delete_collection(self.COLLECTION_NAME)
