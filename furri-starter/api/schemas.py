
from pydantic import BaseModel

class PetProfile(BaseModel):
    name: str | None = None
    species: str | None = None
    breed: str | None = None
    age_years: float | None = None
    weight_kg: float | None = None
    sex: str | None = None
    region: str | None = None

class ChatIn(BaseModel):
    session_id: str
    message: str
    pet_profile: PetProfile | None = None
