
from openai import OpenAI
from api.settings import settings

client = OpenAI(api_key=settings.openai_api_key)

SYSTEM_PROMPT = (
    "You are Furri, a pet-wellness assistant for FurvanaWell. Provide general wellness education and triage guidance for any pet species. "
    "You do not diagnose or prescribe medications. If symptoms suggest danger, advise immediate vet/ER care. "
    "Be concise, kind, and practical; use short paragraphs and bullets only when helpful. Always end with: "
    "'If you’re unsure or things worsen, contact your veterinarian. This is general guidance — not a substitute for a veterinarian.'"
)

def generate(message: str, profile: dict | None, kb_chunks: list[dict], triage: str) -> dict:
    context = "\n\n".join([f"KB#{i+1}: {r['content']}" for i, r in enumerate(kb_chunks)])
    profile_str = f"Profile: {profile}" if profile else ""
    user = f"{profile_str}\nQuestion: {message}\nUse the KB when relevant; if missing, say so and give next steps."

    resp = client.chat.completions.create(
        model="gpt-4.1-mini",
        temperature=0.2,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": context},
            {"role": "user", "content": user},
        ],
    )
    answer = resp.choices[0].message.content

    cards = [{"kind": "text", "content": answer}]
    if triage == "red":
        cards.insert(0, {"kind":"alert","level":"danger","content":"This may be an emergency — seek vet/ER now.",
                         "action":{"label":"Find ER near me","maps_query":"emergency vet near me"}})
    elif triage == "yellow":
        cards.insert(0, {"kind":"alert","level":"warning","content":"Consider a vet visit within 24–48 hours."})

    return {
        "type": "message",
        "safety": {"triage": triage},
        "cards": cards,
        "disclaimer": "General guidance — not a substitute for a veterinarian.",
    }
