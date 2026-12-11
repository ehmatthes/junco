"""Module to manage all interactions with OpenAI models."""

from openai import OpenAI

class OpenAIModel:
    """A class for interacting with OpenAI models."""

    def __init__(self):
        """Initialize a client that can be used to make a series of calls."""
        self.client = OpenAI()
        self.model="gpt-6-luna"

    def get_response(self, prompt=""):
        """Get a reponse to a prompt."""
        response = self.client.responses.create(
            model=self.model,
            input=prompt,
        )

        return response.output_text

def get_model():
    """Allow junco to get a single long-lived OpenAI client."""
    return OpenAIModel()

