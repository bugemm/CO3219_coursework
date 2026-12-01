import psycopg
import json


def get_story(connection, story_id):
    with connection.cursor() as cursor:
        cursor.execute(
            """
            SELECT story_id, version, title, plot,
                   characters, dialogue, status
            FROM stories
            WHERE story_id = %s;
            """,
            (story_id,)
        )

        row = cursor.fetchone()

        if row is None:
            return None

        return {
            "story_id": row[0],
            "version": row[1],
            "title": row[2],
            "plot": row[3],
            "characters": row[4],
            "dialogue": row[5],
            "status": row[6]
        }


def update_story(connection, story_id, expected_version,
                 new_plot, new_dialogue):

    with connection.cursor() as cursor:
        cursor.execute(
            """
            UPDATE stories
            SET plot = %s,
                dialogue = dialogue || %s::jsonb,
                version = version + 1
            WHERE story_id = %s
              AND version = %s
            RETURNING version;
            """,
            (
                new_plot,
                json.dumps([new_dialogue]),
                story_id,
                expected_version
            )
        )

        result = cursor.fetchone()

        if result is None:
            return None

        return result[0]

