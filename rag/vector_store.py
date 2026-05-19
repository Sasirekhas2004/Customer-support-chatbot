from sentence_transformers import SentenceTransformer
import faiss, pickle, os

MODEL_NAME = "all-MiniLM-L6-v2"
KB_PATH = "app/rag/knowledge_base.txt"
INDEX_PATH = "app/rag/faiss.index"
EMBEDDINGS_PATH = "app/rag/embeddings.pkl"

embedder = SentenceTransformer(MODEL_NAME)

def build_vector_store():
    with open(KB_PATH) as f:
        docs = [line.strip() for line in f if line.strip()]
    emb = embedder.encode(docs)
    index = faiss.IndexFlatL2(emb.shape[1])
    index.add(emb)
    faiss.write_index(index, INDEX_PATH)
    with open(EMBEDDINGS_PATH, "wb") as f:
        pickle.dump((docs, emb), f)

def retrieve(query, k=2):
    if not os.path.exists(INDEX_PATH):
        build_vector_store()
    index = faiss.read_index(INDEX_PATH)
    with open(EMBEDDINGS_PATH, "rb") as f:
        docs, emb = pickle.load(f)
    qv = embedder.encode([query])
    D, I = index.search(qv, k)
    return [docs[i] for i in I[0]]
