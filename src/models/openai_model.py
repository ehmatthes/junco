"""Module to manage all interactions with OpenAI models."""

from openai import OpenAI

class OpenAIModel:
    """A class for interacting with OpenAI models."""

    def __init__(self):
        """Initialize a client that can be used to make a series of calls."""
        self.client = OpenAI()
        self.model="gpt-6-luna"
        self.previous_response_id = None

    def get_response(self, prompt=""):
        """Get a reponse to a prompt."""
        if self.previous_response_id is not None:
            response = self.client.responses.create(
                model=self.model,
                input=prompt,
                previous_response_id=self.previous_response_id
            )
        else:
            response = self.client.responses.create(
                model=self.model,
                input=prompt,
            )

        # Store this response id for the next call.
        self.previous_response_id = response.id

        return response.output_text

def get_model():
    """Allow junco to get a single long-lived OpenAI client."""
    return OpenAIModel()

