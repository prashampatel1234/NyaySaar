from pinecone import Pinecone
from app.config.settings import settings


class PineconeClient:
    def __init__(self):
        self.pc = Pinecone(api_key=settings.PINECONE_API_KEY)
        self.index = self.pc.Index(settings.PINECONE_INDEX_NAME)

    # UPSERT
    def upsert(self, records: list, batch_size: int = 100):
        for i in range(0, len(records), batch_size):
            batch = records[i:i + batch_size]
            self.index.upsert(vectors=batch)

    # QUERY
    def query(self, vector, top_k=5, filter=None):
        return self.index.query(
            vector=vector,
            top_k=top_k,
            include_metadata=True,
            filter=filter
        )