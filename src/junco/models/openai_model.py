"""Module to manage all interactions with OpenAI models."""

from openai import OpenAI
from junco.tools import project

class OpenAIModel:
    """A class for interacting with OpenAI models."""

    def __init__(self):
        """Initialize a client that can be used to make a series of calls."""
        self.client = OpenAI()
        self.model = "gpt-6-luna"
        self.previous_response_id = None

    def get_response(self, prompt=""):
        """Get a response to a prompt."""
        kwargs = {
            "model": self.model,
            "input": prompt,
            "tools": project.tools,
        }
        if self.previous_response_id is not None:
            kwargs["previous_response_id"] = self.previous_response_id
        response = self.client.responses.create(**kwargs)

        # Store the current response id for the next call.
        self.previous_response_id = response.id

        # Look for tool calls.
        for item in response.output:
            if item.type == "function_call":
                response = self.call_tool(
                    tool_name=item.name,
                    call_id=item.call_id,
                )
                self.previous_response_id = response.id

        return response.output_text

    def call_tool(self, tool_name="", call_id=None):
        """Make a tool call, and send the result to the client."""
        # Make local tool call.
        tool = getattr(project, tool_name)
        tool_output = tool()

        # Send result to client.
        response = self.client.responses.create(
            model=self.model,
            tools=project.tools,
            previous_response_id=self.previous_response_id,
            input=[
                {
                    "type": "function_call_output",
                    "call_id": call_id,
                    "output": tool_output,
                }
            ],
        )

        return response

def get_model():
    # Return an instance of the model that Junco can use.
    return OpenAIModel()
