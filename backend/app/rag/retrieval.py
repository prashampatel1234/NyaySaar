# app/rag/retrieval.py

from app.rag.embedding_store import embed_text, get_index


def retrieve_documents(query, doc_id, top_k: int = 5):
    query_embedding = embed_text(query, is_query=True)

    index = get_index()

    results = index.query(
        vector=query_embedding,
        top_k=top_k,
        include_metadata=True,
        filter={"doc_id": {"$eq": doc_id}}
    )

    docs = []

    for match in results["matches"]:
        if "metadata" in match and "text" in match["metadata"]:
            docs.append(match["metadata"]["text"])

    return docs