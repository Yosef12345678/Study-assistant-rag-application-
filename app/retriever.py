import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction
from app.config import settings

client = chromadb.PersistentClient(path=settings.chroma_path)

# Make sure this says "retrieve"
def retrieve(subject: str, query: str, k: int = None):
    k = k or settings.top_k
    try:
        collection = client.get_collection(
            name=f"subject_{subject}",
            embedding_function=SentenceTransformerEmbeddingFunction()
        )
    except Exception:
        return []

    results = collection.query(query_texts=[query], n_results=k)

    hits = []
    if results["documents"]:
        for doc, meta, dist in zip(
            results["documents"][0],
            results["metadatas"][0],
            results["distances"][0],
        ):
            hits.append({
                "text": doc,
                "source": meta["source"],
                "page": meta["page"],
                "subject": meta["subject"],
                "distance": dist,
            })
    return hits

# Make sure this says "retrieve_all"
def retrieve_all(query: str, k_per_subject: int = 3, total_limit: int = 8):
    all_hits = []
    try:
        collections = client.list_collections()
        for c in collections:
            subj = c.name.replace("subject_", "")
            hits = retrieve(subj, query, k=k_per_subject)
            all_hits.extend(hits)
    except Exception:
        pass

    all_hits.sort(key=lambda x: x["distance"])
    return all_hits[:total_limit]