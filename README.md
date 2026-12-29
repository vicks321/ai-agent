# ai-alpha

A small local coding agent built in Python using the OpenAI SDK (pointed at OpenRouter). I'm building this as a learning project to understand how LLM tool calling actually works under the hood—where the model only decides *what* to run, and my Python code handles actually running it.

## What it does right now

You pass a prompt from the terminal, the model picks one of the available tools, and the script runs that tool inside a sandboxed `calculator/` folder:

- List files and directories (`get_files_info`)
- Read file contents (`get_file_content`)
- Create or overwrite files (`write_file`)
- Run Python scripts (`run_python_file`)

At the moment, it runs the requested tool and prints the output (when `--verbose` is enabled), rather than feeding the result back into the model in a multi-step loop. That's the next thing to wire up.

## Safety boundary

The LLM never sees or controls the `working_directory` argument. Tool schemas omit it completely, and `call_function.py` injects `working_directory="./calculator"` before calling any function so the agent stays confined to that folder instead of wandering around the rest of the machine.

## Project layout

- `main.py` — CLI entry point (`argparse`), OpenRouter API call, and tool-call handling
- `call_function.py` — holds `available_functions`, maps tool names to real Python functions, and dispatches calls
- `prompts.py` — system prompt describing what the agent can do
- `config.py` — shared configuration values
- `functions/` — individual tool functions and their JSON schemas
- `calculator/` — the sandboxed workspace the agent operates on
- `test_*.py` — standalone scripts to test each tool directly

## Setup

You'll need Python, [uv](https://docs.astral.sh/uv/), and an OpenRouter API key.

1. Create a `.env` file in the project root:

   ```env
   OPENROUTER_API_KEY=your_api_key_here
   ```

2. Run commands with `uv run`—it handles installing dependencies from `pyproject.toml` and `uv.lock` automatically.

## Usage

Basic run:

```bash
uv run main.py "list the files in the working directory"
```

Pass `--verbose` to see the prompt, token counts, function arguments, and tool output:

```bash
uv run main.py "use run_python_file to run tests.py" --verbose
uv run main.py "use get_file_content to get the contents of lorem.txt" --verbose
uv run main.py "use write_file to create a new notes.txt file with 'hello'" --verbose
```

To run the tool test scripts directly:

```bash
uv run test_get_files_info.py
uv run test_get_file_content.py
uv run test_write_file.py
uv run test_run_python_file.py
```

*Note: This currently uses the `openrouter/free` model, so tool-calling reliability can vary slightly from run to run.*

## Next up

- Feed tool responses back into the conversation history so the agent can loop, inspect results, and answer in plain text.
- Clean up prompt/output handling once the full loop is working.