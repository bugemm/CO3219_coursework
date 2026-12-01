from fastapi import FastAPI
from pydantic import BaseModel

from dialogue_agent import generate_dialogue

app = FastAPI()


class DialogueRequest(BaseModel):
    story: dict
    proposed_plot: str
    character_response: str


@app.post("/generate-dialogue")
def generate_dialogue_endpoint(request: DialogueRequest):

    dialogue, review_feedback = generate_dialogue(
        request.story,
        request.proposed_plot,
        request.character_response
    )

    return {
        "dialogue": dialogue,
        "review_feedback": review_feedback
    }


@app.get("/health")
def health():
    return {"status": "ok"}
