
import json
from sqlalchemy import create_engine, text
from api.retriever import embed
from api.settings import settings

engine = create_engine(settings.database_url, pool_pre_ping=True)

with open("db/seed_kb.json", "r", encoding="utf-8") as f:
    docs = json.load(f)

with engine.begin() as conn:
    for doc in docs:
        conn.execute(text(
            "INSERT INTO kb_docs (doc_id, species, life_stage, topics, region, risk_level, content, source_url, reviewed_by, review_date) "
            "VALUES (:doc_id, :species, :life_stage, :topics, :region, :risk_level, :content, :source_url, :reviewed_by, :review_date) "
            "ON CONFLICT (doc_id) DO NOTHING"
        ), {**doc, "source_url": None, "reviewed_by": None, "review_date": None})

embs = embed([d["content"] for d in docs])
from sqlalchemy import text as sqltext
with engine.begin() as conn:
    for doc, emb in zip(docs, embs):
        conn.execute(sqltext(
            "INSERT INTO kb_embeddings (doc_id, embedding) VALUES (:doc_id, :embedding) "
            "ON CONFLICT (doc_id) DO UPDATE SET embedding = EXCLUDED.embedding"
        ), {"doc_id": doc["doc_id"], "embedding": emb})

print("KB loaded.")
