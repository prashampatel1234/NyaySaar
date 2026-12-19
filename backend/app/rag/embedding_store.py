#embedding store

from typing import List
from pinecone import Pinecone
from sentence_transformers import SentenceTransformer
from app.config.settings import settings
from .chunking import Chunk

# Load embedding model lazily
_model = None
_index = None


def get_model():
    global _model

    if _model is None:
        print(f"Loading embedding model ({settings.HF_MODEL_NAME})...")
        _model = SentenceTransformer(settings.HF_MODEL_NAME)

    return _model


def get_index():
    global _index

    if _index is None:
        pc = Pinecone(api_key=settings.PINECONE_API_KEY)
        _index = pc.Index(settings.PINECONE_INDEX_NAME)

    return _index

def embed_text(text: str, is_query: bool = False):
    model = get_model()

    prefix = "query: " if is_query else "passage: "
    formatted_text = prefix + text

    embedding = model.encode([formatted_text])[0]
    return embedding.tolist()

def embed_texts(texts: List[str]) -> List[List[float]]:
    model = get_model()

    formatted = ["passage: " + t for t in texts]
    return model.encode(formatted).tolist()
    
def upsert_chunks(chunks: List[Chunk]):
    texts = [c.text for c in chunks]

    print("Generating embeddings...")
    vectors = embed_texts(texts)

    records = [
        chunk.to_pinecone_record(vec)
        for chunk, vec in zip(chunks, vectors)
    ]

    print("Uploading to Pinecone...")
    batch_size = 100
    
    index = get_index()

    for i in range(0, len(records), batch_size):
        index.upsert(vectors=records[i:i + batch_size])

    print("Done storing embeddings!")