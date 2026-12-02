# Calculator

This small command-line calculator is part of a Boot.dev practice repository. It gives the coding agent a project it can read, run, and fix.

The calculator supports addition (`+`), subtraction (`-`), multiplication (`*`), and division (`/`). It handles multiplication and division before addition and subtraction.

## Run the calculator

From the repository root, run the command below. Put the expression in quotes and leave a space on each side of every operator. The calculator runs without an API key.

```sh
uv run calculator/main.py "3 + 7 * 2"
```

The calculator prints the expression and result as JSON.

```json
{
  "expression": "3 + 7 * 2",
  "result": 17
}
```

## Run the tests

```sh
uv run calculator/tests.py
```
