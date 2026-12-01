
import psycopg
import httpx
from getpass import getpass

from agent_client import (
    request_plot,
    request_character,
    request_dialogue
)
from story_repository import get_story, update_story

TEST_MODE = True


def coordinate_story():

    print("Orchestrator started")

    password = getpass("Enter your PostgreSQL password: ")

    try:
        with psycopg.connect(
            host="localhost",
            port=5432,
            dbname="storytelling_db",
            user="postgres",
            password=password
        ) as connection:

            print("Connected to PostgreSQL!")

            story = get_story(connection, 1)

            if story is None:
                print("Story not found.")
                return

            print("Current story:", story["plot"])
            print("Current version:", story["version"])

            # Request new plot from Plot Agent API
            proposed_plot = request_plot(story)
            print("\nPlot Agent proposal:", proposed_plot)

            # Request character reaction from Character Agent API
            character_response = request_character(
                story,
                proposed_plot
            )
            print("\nCharacter Agent response:", character_response)

            # Request dialogue and review from Dialogue Agent API
            dialogue, review_feedback = request_dialogue(
                story,
                proposed_plot,
                character_response
            )

            print("\nDialogue Agent response:", dialogue)
            print("\nReview feedback:", review_feedback)

            if proposed_plot == story["plot"]:
                print("No new plot event was proposed.")

            elif review_feedback.startswith("APPROVED:"):

                if TEST_MODE:
                    print("\nTEST MODE: Story approved.")
                    print("No changes saved to PostgreSQL.")
                    return

                new_version = update_story(
                    connection,
                    story["story_id"],
                    story["version"],
                    proposed_plot,
                    dialogue
                )

                if new_version is None:
                    print("Story update rejected: Version conflict.")
                else:
                    print("Story saved successfully!")
                    print("New story version:", new_version)

            else:
                print("Story rejected by Review Agent.")
                print("No changes saved.")

    except psycopg.Error as error:
        print("Database error:", error)

    except httpx.HTTPError as error:
        print("Agent communication error:", error)


if __name__ == "__main__":
    coordinate_story()
