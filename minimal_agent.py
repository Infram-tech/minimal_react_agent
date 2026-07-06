"""Minimal ReAct agent loop, built to be imported and edited. No dependencies, no bullshits"""
import json, re, requests
from typing import Callable

# Optional: add 'Tools' natively to package if llm provider supports this.
def call_llm(messages: list[dict], model: str, url: str, api_key: str) -> str:
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    payload = {"model": model, "messages": messages}

    response = requests.post(url, headers=headers, json=payload)
    if response.status_code != 200:
        raise Exception(f"MinimalReact error: {response.status_code}, {response.text}")

    return response.json()["choices"][0]["message"]["content"]

# Default parser expects ```python ... ``` fenced code blocks.
def parse_fenced_code(response_content: str) -> str | None:
    actions = re.findall(r"```[^\n]*\n(.*?)```", response_content, re.DOTALL)
    return actions[0].strip() if len(actions) == 1 else None

class ReactAgent:
    def __init__(
        self,
        model: str,
        url: str,
        api_key: str = "",
        system_prompt: str = "",
        log_path: str = "",
        parse_action: Callable[[str], str | None] = parse_fenced_code,
    ):
        self.model = model
        self.url = url
        self.api_key = api_key
        self.log_path = log_path
        self.parse_action = parse_action
        self.history: list[dict] = [{"role": "system", "content": system_prompt}]

    def step(self, env_input: str | None = None) -> tuple[str | None, str]:
        """Send env_input (None on the first step) and return (parsed_action, raw_response)."""
        if env_input is not None:
            self.history.append({"role": "user", "content": env_input})

        response = call_llm(self.history, self.model, self.url, self.api_key)
        self.history.append({"role": "assistant", "content": response})

        if self.log_path:
            with open(self.log_path, "w") as f:
                json.dump({"messages": self.history}, f)

        return self.parse_action(response), response
