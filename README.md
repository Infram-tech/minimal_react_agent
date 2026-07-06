# Minimal ReAct Agent

A tiny ReAct agent loop against any OpenAI-compatible chat API. Copy `minimal_agent.py` into your project and import from it.

- `minimal_agent.py` — `ReactAgent` (holds the message history, calls the model, parses the next action) plus the `call_llm` and `parse_fenced_code` helpers it's built from. Defaults to parsing ` ```...``` ` fences (any or no language tag); pass `parse_action=parse_code_block` (or your own) if you want `<code_block>` tags instead.
- `examples/` — a few different "worlds" wired up to the same loop (plain shell, sandboxed shell, persistent Python REPL). See `examples/README.md`.

Every ReAct loop looks like this:

```python
agent = ReactAgent(model, url, api_key, system_prompt, log_path)
env_output = None

while True:
    action, response = agent.step(env_output)
    env_output = world.act(action)

    if world.finished():
        break
```

When the agent itself so is simple, only the world handling & context management is left.

Run an example:

```
MODEL=... LLM_URL=... API_KEY=... python examples/bash_subprocess.py
```
