from fastapi import FastAPI
from pydantic import BaseModel

from plot_agent import generate_plot

app = FastAPI()


class PlotRequest(BaseModel):
    plot: str


@app.post("/generate-plot")
def generate_plot_endpoint(request: PlotRequest):

    story = {
        "plot": request.plot
    }

    updated_plot = generate_plot(story)

    return {
        "updated_plot": updated_plot
    }


@app.get("/health")
def health():
    return {"status": "ok"}
