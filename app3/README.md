# app3 - LLM Orchestrator + S3 upload (LangGraph)

## Overview
A LangGraph that routes between an LLM chatbot and an S3 uploader:
- orchestrator decides the path based on state
  - No `file_name` and `file_content` → go to `chatbot`
  - Have `file_name` and `file_content` but no `bucket_name` → go to `s3_uploader`
  - Otherwise → `end`
- chatbot asks an LLM (via LangChain) to return JSON with `file_name` and `file_content`
- s3_uploader uploads that content to S3

Saves a diagram to `architecture.png` at the repo root.

## Requirements
- Python 3.11+
- Packages:
  - langgraph
  - python-dotenv
  - openai, langchain-openai, langchain-core
  - boto3

Install:
```bash
pip install langgraph python-dotenv openai langchain-openai langchain-core boto3
```

## How to run
From the repo root:
```bash
python3 -m app3.main
```
Default run sends a Vietnamese question to the chatbot and prints a success message.

## Environment
Set your keys before running (required for LLM; S3 optional but needed to upload):
- `OPENAI_API_KEY`
- `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` (only if using S3 upload)

You can also place them in a `.env` file at repo root (loaded via `dotenv`).

## State
Input (`app3/context.py`):
- `messages: list[dict]` (Chat-style messages: e.g. `{role, content}`)
- Optional: `file_name: str`, `file_content: str`, `bucket_name: str`

Output:
- After `chatbot`: `file_name`, `file_content` are set from the LLM JSON
- After `s3_uploader`: `bucket_name` is set (upload attempted via `boto3`)

## Notes
- Running overwrites `architecture.png` (shared with other apps).
- S3 bucket is configured in code: `S3Uploader(bucket_name='pathlight-datalake')` and region `ap-southeast-1`.
- The LLM model name is set in code (`gpt-5-nano` in `app3/main.py`). Adjust to a model available to your account if needed.
- Edit the initial prompt or state in `app3/main.py` to try different behaviors.
