from google import genai

client = genai.Client()


def develop_character(story, proposed_plot):

    character = story["characters"][0]

    name = character["name"]
    personality = character["personality"]

    prompt = f"""
    You are the Character Agent in a storytelling system.

    Current story:
    {story["plot"]}

    Updated plot:
    {proposed_plot}

    Character name: {name}
    Character personality: {personality}

    Describe how this character reacts to the latest
    event in the updated plot.

    Rules:
    1. Write only 1 or 2 sentences.
    2. Keep the reaction consistent with the personality.
    3. Do not repeat previous story events.
    4. Return only the character's reaction.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    if not response.text or not response.text.strip():
        raise ValueError("Gemini did not generate a character reaction.")

    return response.text.strip()
