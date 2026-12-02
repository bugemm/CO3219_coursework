import httpx
import os


def request_plot(story):

    response = httpx.post(
        os.getenv("PLOT_URL", "http://127.0.0.1:8011") + "/generate-plot",
        json={
            "plot": story["plot"]
        },
        timeout=60.0
    )

    response.raise_for_status()

    return response.json()["updated_plot"]


def request_character(story, proposed_plot):

    response = httpx.post(
        os.getenv("CHARACTER_URL", "http://127.0.0.1:8012") + "/develop-character",
        json={
            "story": story,
            "proposed_plot": proposed_plot
        },
        timeout=60.0
    )

    response.raise_for_status()

    return response.json()["character_response"]


def request_dialogue(story, proposed_plot, character_response):

    response = httpx.post(
        os.getenv("DIALOGUE_URL", "http://127.0.0.1:8013") + "/generate-dialogue",
        json={
            "story": story,
            "proposed_plot": proposed_plot,
            "character_response": character_response
        },
        timeout=120.0
    )

    response.raise_for_status()

    result = response.json()

    return result["dialogue"], result["review_feedback"]
