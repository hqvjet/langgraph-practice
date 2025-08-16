# LangGraph Practice

A small collection of LangGraph examples demonstrating sequential flows, conditional routing, and an LLM-orchestrated S3 upload. Each app is self-contained and runnable from the repo root.

## Project Map

- app1: simple sequential pipeline (greet → add age → list skills)
- app2: conditional routing (sqrt vs equation) with validation
- app3: orchestrator that routes between an LLM chatbot and an S3 uploader

## Architecture Snapshots

![app1](./assets/app1_architecture.png)

![app2](./assets/app2_architecture.png)

![app3](./assets/app3_architecture.png)

## Requirements

- Python 3.11+
- Packages:
  - langgraph (all apps)
  - python-dotenv (app3)
  - openai, langchain-openai, langchain-core (app3)
  - boto3 (app3)

Install (one-shot):
```bash
pip install langgraph python-dotenv openai langchain-openai langchain-core boto3
```

## Run
From the repo root:
- app1: `python3 -m app1.main`
- app2: `python3 -m app2.main`
- app3: `python3 -m app3.main`

Each run writes a diagram image to `assets/` (see above). A shared `architecture.png` at the root may be overwritten.

## Environment (app3)
Set the following (or use a `.env` at repo root):
- `OPENAI_API_KEY` (required for LLM)
- `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY` (required for S3 upload)

The S3 bucket/region defaults are in `app3/agents.py` (`pathlight-datalake`, `ap-southeast-1`).

## Notes
- Edit the payloads in each `main.py` to try different inputs.
- Models and bucket names can be changed in code as needed.
