# app2 - Conditional LangGraph demo

## Overview
A LangGraph with routing and validation:
- route_node chooses path:
  - Only `x`: validate then compute `sqrt(x)`
  - `x` and `y`: validate then compute `x + y`
  - Neither: end early
- Validation raises on invalid input (e.g., negative `x`; or `x != y`).

Saves a diagram to `architecture.png` at the repo root.

## Requirements
- Python 3.11+
- langgraph

Install:
```bash
pip install langgraph
```

## How to run
From the repo root:
```bash
python3 -m app2.main
```
Runs with sample `{"x": 2.3}` and prints `result`.

## State
Input (`app2/context.py`): x: float; y: float (optional for sqrt)
Output: result: float | str (set during execution)

## Examples
- Square root: provide only non-negative `x`
- Equation: provide `x` and `y` with `x == y`

## Notes
- Running overwrites `architecture.png` (shared with app1).
- Edit the payload in `app2/main.py` to try different inputs.
