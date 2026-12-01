from google import genai

client = genai.Client()


def generate_dialogue(story, proposed_plot, character_response):

    character_name = story["characters"][0]["name"]

    prompt = f"""
    You are the Dialogue Agent in a storytelling system.

    Existing story:
    {story["plot"]}

    Proposed updated plot:
    {proposed_plot}

    Character reaction:
    {character_response}

    Character name: {character_name}

    Write one short line of dialogue spoken by the character.

    Rules:
    1. The dialogue should fit the character's situation.
    2. Do not repeat previous dialogue.
    3. Return only the dialogue.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    if not response.text or not response.text.strip():
        raise ValueError("Gemini did not generate dialogue.")

    dialogue = response.text.strip()

    # Review the proposed changes
    review_prompt = f"""
    You are reviewing a collaborative story.

    Existing story:
    {story["plot"]}

    Proposed updated plot:
    {proposed_plot}

    Character reaction:
    {character_response}

    New dialogue:
    {dialogue}

    Check whether the new content contradicts the existing
    story or repeats an event that has already happened.

    If the content makes sense, respond:
    APPROVED: followed by a short reason.

    If there is a clear contradiction or repeated event, respond:
    REJECTED: followed by a short reason.

    Return only one line.
    """

    review_response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=review_prompt
    )

    if not review_response.text or not review_response.text.strip():
        raise ValueError("Gemini did not return review feedback.")

    review_feedback = review_response.text.strip()

    # Reject unexpected review responses
    if not review_feedback.startswith(("APPROVED:", "REJECTED:")):
        review_feedback = "REJECTED: Review response was unclear."

    return dialogue, review_feedback

