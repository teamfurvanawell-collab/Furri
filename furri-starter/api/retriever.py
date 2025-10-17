
from sqlalchemy import text, create_engine
from api.settings import settings
from openai import OpenAI

client = OpenAI(api_key=settings.openai_api_key)
engine = create_engine(settings.database_url, pool_pre_ping=True)

EMBED_MODEL = "text-embedding-3-large"

def embed(texts: list[str]) -> list[list[float]]:
    resp = client.embeddings.create(model=EMBED_MODEL, input=texts)
    return [d.embedding for d in resp.data]

def search_kb(query: str, k: int = 6):
    [q_emb] = embed([query])
    with engine.begin() as conn:
        rows = conn.execute(text(
            """
            SELECT d.doc_id, d.content, d.species, d.topics, 1 - (e.embedding <=> :q) AS score
            FROM kb_embeddings e
            JOIN kb_docs d USING (doc_id)
            ORDER BY e.embedding <=> :q
            LIMIT :k
            """
        ), {"q": q_emb, "k": k}).mappings().all()
    return list(rows)
