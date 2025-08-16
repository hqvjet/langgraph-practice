# app1 - Sequential LangGraph demo

## Overview
A simple LangGraph pipeline with three sequential nodes:
- first: greet the user by name
- second: add the user’s age
- third: list the user’s skills

Saves a diagram of the graph to `architecture.png` at the repo root.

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
python3 -m app1.main
```
Prints the composed `message`.

## State
Input (`app1/context.py`): name: str, age: int, skills: list[str]
Output: message: str (added during execution)

## Notes
- Running overwrites `architecture.png` in the project root.
- Edit the payload in `app1/main.py` to try your data.
