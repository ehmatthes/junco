"""Tools that models can call to interact with a project."""

import sys
import subprocess
import shlex

tools = [
    {
        "type": "function",
        "name": "list_project_dir",
        "description": "Get a listing of all files in the project directory.",
        "parameters": {
            "type": "object",
            "properties": {},
            "additionalProperties": False,
        },
    },
]

def list_project_dir():
    """Get a listing of all files in the project directory."""
    # Use `git ls-files` on Windows, `tree` everywhere else.
    if sys.platform == "win32":
        cmd = "git ls-files --cached --others --exclude-standard"
    else:
        cmd = "tree -a --gitignore -I .git -I __pycache__"

    # Make the terminal call and return the output.
    cmd_parts = shlex.split(cmd)
    result = subprocess.run(cmd_parts, capture_output=True, text=True)
    return result.stdout
