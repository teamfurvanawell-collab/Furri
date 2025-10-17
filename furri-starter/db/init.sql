
CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE IF NOT EXISTS kb_docs (
  id BIGSERIAL PRIMARY KEY,
  doc_id TEXT UNIQUE,
  species TEXT[],
  life_stage TEXT[],
  topics TEXT[],
  region TEXT[],
  risk_level TEXT DEFAULT 'low',
  content TEXT NOT NULL,
  source_url TEXT,
  reviewed_by TEXT,
  review_date DATE,
  created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS kb_embeddings (
  doc_id TEXT PRIMARY KEY REFERENCES kb_docs(doc_id) ON DELETE CASCADE,
  embedding vector(1536)
);

CREATE INDEX IF NOT EXISTS idx_kb_embeddings ON kb_embeddings USING ivfflat (embedding vector_cosine_ops) WITH (lists = 100);
