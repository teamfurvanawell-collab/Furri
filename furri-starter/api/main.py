
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter
from slowapi.util import get_remote_address
from api.schemas import ChatIn
from api.triage import score
from api.retriever import search_kb
from api.llm import generate
from api.settings import settings

limiter = Limiter(key_func=get_remote_address)

app = FastAPI(title="Furri API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins if settings.allowed_origins != ["*"] else ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/healthz")
async def healthz():
    return {"status":"ok"}

@app.post("/chat")
@limiter.limit(settings.rate_limit)
async def chat(inp: ChatIn):
    triage = score(inp.message)
    kb = search_kb(inp.message, k=6)
    data = generate(inp.message, inp.pet_profile.model_dump() if inp.pet_profile else None, kb, triage)
    return data
