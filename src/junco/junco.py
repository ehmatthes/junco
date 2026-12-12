import argparse
from pathlib import Path

from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Static, TextArea, Button, RichLog
from textual.containers import Horizontal, Vertical

from .models import openai_model

class JuncoApp(App):
    """A Textual app that serves as a simple harness for AI models."""

    CSS_PATH = "junco.tcss"
    BINDINGS = [
        ("d", "toggle_dark", "Toggle dark mode"),
        ("ctrl+s", "submit_prompt", "Submit prompt"),
    ]

    def __init__(self, project_dir):
        """Initialize startup attributes."""
        super().__init__()
        self.project_dir = project_dir
        self.title = f"Junco - {self.project_dir}"

        self.provider = "openai"
        if self.provider == "openai":
            self.model = openai_model.get_model()

    def on_mount(self) -> None:
        """Start junco in light mode."""
        self.theme = "textual-light"

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header()
        
        with Horizontal(classes="columns"):
            # Left column.
            with Vertical(classes="rows"):
                self.prompt_box = TextArea()
                self.prompt_box.border_title = "My messages"
                yield self.prompt_box

                yield Button("Submit", variant="primary", compact=True,
                    action="app.submit_prompt")

                self.tool_call_box = Static()
                self.tool_call_box.border_title = "Tool calls"
                yield self.tool_call_box

                self.alert_box = Static()
                self.alert_box.border_title = "Alerts"
                yield self.alert_box

            # Right column.
            self.running_conv_box = RichLog(auto_scroll=True, wrap=True)
            self.running_conv_box.border_title = "Running conversation"
            yield self.running_conv_box
            
        yield Footer()

    def action_submit_prompt(self):
        """Submit the user's prompt to the model."""
        # Write the prompt to the running conversation.
        prompt = self.prompt_box.text
        msg = f"\nMe:\n{prompt}"
        self.running_conv_box.write(content=msg)

        # Clear the prompt box.
        self.prompt_box.clear()

        # Submit prompt to the model.
        self.call_after_refresh(
            self.get_model_response,
            prompt,
        )

        # Return focus to the prompt box.
        self.prompt_box.focus()


    def action_toggle_dark(self) -> None:
        """Toggle light and dark mode."""
        if self.theme == "textual-light":
            self.theme = "textual-dark"
        else:
            self.theme = "textual-light"

    def get_model_response(self, prompt=""):
        """Get a response from the model."""
        response = self.model.get_response(prompt)
        
        # Write response to the running conversation.
        msg = f"\nModel:\n{response}"
        self.running_conv_box.write(content=msg)


def main():
    # Define a minimal CLI.
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--project-dir",
        required=True,
        help="Project directory Junco will have access to.")
    args = parser.parse_args()

    # Make sure we're given a directory.
    project_dir = Path(args.project_dir).expanduser().resolve()
    if not project_dir.is_dir():
        msg = f"{project_dir} is not a valid directory."
        parser.error(msg)

    # Pass the project directory to the app.
    app = JuncoApp(project_dir)
    app.run()

if __name__ == "__main__":
    main()
