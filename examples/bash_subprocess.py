import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from minimal_agent import ReactAgent

SYSTEM_PROMPT = (
    "Solve the task by writing a shell command in a ```bash ... ``` code fence. "
    "Reply with DONE once solved."
)


def execute_action(command: str) -> str:
    result = subprocess.run(
        command,
        shell=True,
        text=True,
        env=os.environ,
        encoding="utf-8",
        errors="replace",
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=30,
    )
    return result.stdout


agent = ReactAgent(
    model=os.environ["MODEL"],
    url=os.environ["LLM_URL"],
    api_key=os.environ.get("API_KEY", ""),
    system_prompt=SYSTEM_PROMPT,
)

env_output = "Task: find how many .py files are in the current directory."

while True:
    action, response = agent.step(env_output)

    if "DONE" in response:
        break

    env_output = execute_action(action) if action else "No code block found, use a ```bash fence."

print(response)
