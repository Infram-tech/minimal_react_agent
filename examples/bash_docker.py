import atexit
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from minimal_agent import ReactAgent

IMAGE = os.environ.get("IMAGE", "python:3.12-slim")

SYSTEM_PROMPT = (
    "Solve the task by writing a shell command in a ```bash ... ``` code fence. "
    "You're in a fresh container, working directory and installed packages persist across turns. "
    "Reply with DONE once solved."
)

container_id = subprocess.run(
    ["docker", "run", "-d", "--rm", IMAGE, "sleep", "infinity"],
    text=True,
    stdout=subprocess.PIPE,
    check=True,
).stdout.strip()
atexit.register(lambda: subprocess.run(["docker", "stop", container_id], stdout=subprocess.DEVNULL))


def execute_action(command: str) -> str:
    result = subprocess.run(
        ["docker", "exec", container_id, "bash", "-c", command],
        text=True,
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

env_output = "Task: write the number 42 to /tmp/value.txt, then in a later step read it back and print double that value."

while True:
    action, response = agent.step(env_output)

    if "DONE" in response:
        break

    env_output = execute_action(action) if action else "No code block found, use a ```bash fence."

print(response)
