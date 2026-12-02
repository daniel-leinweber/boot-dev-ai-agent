# AI coding agent

This is a practice repository for the Boot.dev AI agent course. It contains a small Python coding agent that takes a request from the command line and uses a language model to work on it.

The agent uses the `calculator/` folder as its working directory. It can list and read files, edit code, and run Python scripts. It sends the results of each tool call back to the model so the model can decide what to do next. The agent stops when it has a final answer or after 20 model calls.

## Run the agent

You'll need Python 3.14 or newer, `uv`, and an OpenRouter API key. Create a `.env` file in the repository root with this line, replacing `your_key_here` with your own key. Git ignores this file.

```dotenv
OPENROUTER_API_KEY=your_key_here
```

From the repository root, ask the agent a question about the calculator.

```sh
uv run main.py "How does the calculator print its result?"
```

Add `--verbose` to see tool arguments, tool results, and token counts. For instructions on running the calculator directly, see the [calculator README](calculator/README.md).
