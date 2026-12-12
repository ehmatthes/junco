"""Module to manage all interactions with OpenAI models."""

from openai import OpenAI

class OpenAIModel:
    """A class for interacting with OpenAI models."""

    def __init__(self):
        pass

    def get_response(self, prompt=""):
        """Get a reponse to a prompt."""
        response = "Hello from OpenAI! (placeholder)"
        return response

def get_model():
    # Return an instance of the model that Junco can use.
    return OpenAIModel()
