"""Module to manage all interactions with OpenAI models."""

from openai import OpenAI

def get_response(prompt=""):
    """Get a reponse to a prompt."""
    client = OpenAI()
    response = client.responses.create(
        model="gpt-6-luna",
        input=prompt,
    )

    return response.output_text
