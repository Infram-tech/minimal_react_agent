# Examples

Each file is a self-contained ReAct loop for a different "world". They all import `ReactAgent` from `minimal_agent.py` in the parent directory and need `MODEL`, `LLM_URL`, and optionally `API_KEY` set.

- `bash_subprocess.py` — the agent writes a shell command in a ` ```bash...``` ` fence, run on the host via `subprocess.run(..., shell=True)`. Simplest, no sandboxing.
- `bash_docker.py` — same shell loop, but commands run via `docker exec` in a single long-lived container (started once, stopped at exit), so the agent is sandboxed while still keeping its working directory and installed packages across turns. Requires Docker running locally.
- `python_repl.py` — the agent writes Python in a ` ```python...``` ` fence, `exec`'d into a persistent `globals` dict every turn, so variables and imports carry over across steps like an IPython session.

Run one:

```
MODEL=... LLM_URL=... API_KEY=... python examples/bash_subprocess.py
MODEL=... LLM_URL=... API_KEY=... python examples/bash_docker.py
MODEL=... LLM_URL=... API_KEY=... python examples/python_repl.py
```
