# Translation Chatbot

This project exposes a simple translation chain powered by LangChain and LangServe. You can run the chain from the command line or host it as a FastAPI service for HTTP access. Use `main.py` for quick CLI experiments and `serve.py` to mount the chain on LangServe routes.

## Getting Started

- **Requirements**
  - macOS or Linux
  - Python 3.9+
  - OpenAI API key

- **Virtual environment and dependencies**
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  python -m pip install --upgrade pip
  python -m pip install -r requirements.txt
  ```

- **Environment variables**

  Create a `.env` file at the project root:

  ```
  OPENAI_API_KEY=sk-...
  ```

  Add any optional LangSmith or LangChain configuration values to the same file.

## Quick Test (CLI)

With the virtual environment active:

```bash
python main.py
```

The script translates the sample text from English to Turkish and prints the result.

## API Server

```bash
python serve.py
```

The FastAPI app exposes the following endpoints:

- `GET /docs/` – OpenAPI documentation
- `GET /translate/playground/` – LangServe playground UI
- `POST /translate/invoke` – Triggers the translation chain
- `POST /translate/stream` and `POST /translate/stream_log` – Optional SSE streaming endpoints

Sample request:

```bash
curl -X POST "http://127.0.0.1:8000/translate/invoke" \
  -H "Content-Type: application/json" \
  -d '{
        "input": {
          "language": "German",
          "text": "How is the weather today?"
        }
      }'
```

The response body returns the translation under `{"output": "..."}`.