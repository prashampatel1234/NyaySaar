import uuid
from typing import List
from app.rag.embedding_store import embed_text, get_index

# Namespace
MEMORY_NAMESPACE = "chat-memory"


# STORE MEMORY
def store_memory(query: str, answer: str, session_id: str):
    try:
        memory_text = f"User: {query}\nAssistant: {answer}"

        vector = embed_text(memory_text, is_query=False)
        memory_id = str(uuid.uuid4())

        get_index().upsert(
            vectors=[
                {
                    "id": memory_id,
                    "values": vector,
                    "metadata": {
                        "type": "memory",
                        "text": memory_text,
                        "session_id": session_id
                    }
                }
            ],
            namespace=MEMORY_NAMESPACE
        )

    except Exception as e:
        print(f"[Memory Store Error]: {e}")


# RETRIEVE MEMORY
def retrieve_memory(query: str, session_id: str, top_k: int = 3) -> List[str]:
    try:
        query_vector = embed_text(query, is_query=True)

        results = get_index().query(
            vector=query_vector,
            top_k=top_k,
            include_metadata=True,
            namespace=MEMORY_NAMESPACE,
            filter={
                "type": "memory",
                "session_id": session_id
            }
        )

        return [
            match.metadata["text"]
            for match in results.matches
        ]

    except Exception as e:
        print(f"[Memory Retrieve Error]: {e}")
        return []