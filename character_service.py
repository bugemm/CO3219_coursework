from fastapi import FastAPI
from pydantic import BaseModel

from character_agent import develop_character

app = FastAPI()


class CharacterRequest(BaseModel):
    story: dict
    proposed_plot: str


@app.post("/develop-character")
def develop_character_endpoint(request: CharacterRequest):

    response = develop_character(
        request.story,
        request.proposed_plot
    )

    return {
        "character_response": response
    }


@app.get("/health")
def health():
    return {"status": "ok"}
