
# AI Government Service Guide — Backend 

This repository contains the Django backend for the AI Government Service Guide. The project exposes REST APIs for services and a chat endpoint that uses an AI provider (OpenAI or Grok).

This README is a step-by-step, with simple explanations and examples showing how a frontend would connect to the backend.

**Quick overview**
- Backend only (no frontend code included). Use the REST API or the chat endpoint from any frontend (React, Vue, mobile app, etc.).
- Data importer: `import_services` command for loading CSVs.

## Requirements
- Python 3.10 or newer
- Git
- An API key for an AI provider (OpenAI or Grok) if you want chat functionality

## Quick start (Windows PowerShell)

1. Clone the repo and enter it:

```powershell
git clone <repo-url>
cd ai-gov-guide
```

2. Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Install Python dependencies:

```powershell
pip install -r requirements.txt
```

4. Environment variables

Copy the example env file and edit the values:

```powershell
Copy-Item .envexample .env
notepad .env
```

Set at minimum the Django settings module and an AI provider key. Example `.env`:

```text
DJANGO_SETTINGS_MODULE=backend.settings
DEBUG=True                          # False in production
# AI provider keys (set the one you use)
OPENAI_API_KEY=sk-...              # OpenAI API key (if using OpenAI)
GROK_API_KEY=grk-...               # Grok API key (if using Grok)
# Select which AI provider the app should use: `openai` or `grok`.
AI_PROVIDER=openai
ALLOWED_HOSTS=127.0.0.1,localhost
```

Note: If you don't plan to use chat, you can ignore the AI keys.

5. Database migrations and sample data

```powershell
python manage.py migrate
python manage.py import_services services.csv
```

6. Run the development server

```powershell
python manage.py runserver
```

The backend will be available at `http://127.0.0.1:8000`.

## Useful commands
- Run tests: `python manage.py test`
- Create superuser: `python manage.py createsuperuser` (then visit `/admin/`)
- Import services from CSV: `python manage.py import_services services.csv`

## API endpoints & examples

- Services (list): `GET /api/services/`
- Chat: `POST /api/chat/` — send a JSON payload `{ "message": "How do I apply for a passport?" }` and get a JSON reply.

Example: curl (chat)

```powershell
curl -X POST http://127.0.0.1:8000/api/chat/ -H "Content-Type: application/json" -d '{"message":"How do I get a passport?"}'
```

Example: fetch from a frontend (JavaScript)

```javascript
async function sendMessage(message) {
  const res = await fetch('http://127.0.0.1:8000/api/chat/', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message })
  });
  const data = await res.json();
  return data.reply;
}

// Usage in a frontend: call sendMessage('How do I apply for a passport?')
```

Tips for frontends connecting to this backend
- The frontend only needs to send HTTP requests to the API endpoints shown above.
- Ensure CORS is allowed for your frontend origin. If CORS isn't configured, install and enable `django-cors-headers` and add your frontend origin to `CORS_ALLOWED_ORIGINS` (or set `CORS_ALLOW_ALL_ORIGINS=True` during local development).
- The chat endpoint does not require the frontend to provide AI keys — the server reads API keys from the environment and forwards requests to the configured provider.
- If you deploy the backend separately from the frontend, set `ALLOWED_HOSTS` and use HTTPS in production.

## How to wire a frontend 

1. Frontend sends POST to `/api/chat/` with `{ message }`.
2. Backend reads `AI_PROVIDER` and the matching API key from environment variables and sends the request to OpenAI or Grok.
3. Backend returns `{ reply: "..." }` to the frontend.

If your frontend needs authentication, add a token system (e.g., JWT) and have the frontend include the token in an `Authorization` header. The backend can then verify tokens before forwarding to the AI provider.

## Grok support

- This project optionally supports the Grok provider as an alternative to OpenAI. To use Grok:
  - Add `GROK_API_KEY` to your `.env` and set `AI_PROVIDER=grok`.
  - The chat endpoint (`POST /api/chat/`) will route requests to the configured provider.

If you want, I can scan the code to confirm exact env var names used by the project and update this README to match.

## Project layout (backend-only)

```
ai-gov-guide/
├── backend/            # Django project configuration (settings, URLs, WSGI/ASGI)
├── services/           # Django app with models, serializers, views, management commands
├── chat/               # Chat app (chat endpoint + models/views)
├── manage.py
├── requirements.txt
├── services.csv
└── db.sqlite3          # SQLite database (development)
```

## Notes & next steps

- This repository does not include frontend source code. To build a UI, create a separate frontend project and point API requests to this backend.
- Consider switching from SQLite to Postgres for production deployments.
- Ensure `DEBUG=False`, proper `ALLOWED_HOSTS`, and HTTPS in production.

If you'd like, I can:
- Commit this README change and create a small `RELEASE_NOTES.md` explaining that the frontend was removed.
- Scan the code to confirm exact env var names and CORS settings and then update this README with precise instructions.

---

```

