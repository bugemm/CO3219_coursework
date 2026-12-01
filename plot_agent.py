from google import genai

client = genai.Client()


def generate_plot(story):

    current_plot = story["plot"]

    prompt = f"""
    You are the Plot Agent in a collaborative storytelling system.

    Current story:
    {current_plot}

    Write ONE new event that continues this story.

    Rules:
    - Keep the event short (1 or 2 sentences).
    - Make sure it follows the existing story.
    - Do not repeat events that already happened.
    - Return only the new event.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    new_event = response.text

    if not new_event or not new_event.strip():
        raise ValueError("Gemini did not generate a plot event.")

    updated_plot = current_plot + " " + new_event.strip()

    return updated_plot

