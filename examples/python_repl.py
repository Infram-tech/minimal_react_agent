import contextlib
import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from minimal_agent import ReactAgent

SYSTEM_PROMPT = (
    "Solve the task by writing Python in a ```python ... ``` code fence. "
    "Variables and imports persist across turns, like an IPython session. "
    "print() anything you want to see. Reply with DONE once solved."
)

repl_globals: dict = {}


def execute_action(code: str) -> str:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(code, repl_globals)
    return buf.getvalue() or "(no output)"


agent = ReactAgent(
    model=os.environ["MODEL"],
    url=os.environ["LLM_URL"],
    api_key=os.environ.get("API_KEY", ""),
    system_prompt=SYSTEM_PROMPT,
)

env_output = "Task: build a list of the first 20 Fibonacci numbers, one step at a time, then print their sum."

while True:
    action, response = agent.step(env_output)

    if "DONE" in response:
        break

    env_output = execute_action(action) if action else "No code block found, use a ```python fence."

print(response)
