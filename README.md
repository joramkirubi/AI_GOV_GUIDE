# AI Government Service Guide — Backend

This repository now contains the Django backend for the AI Government Service Guide. The frontend has been removed; this README documents how to set up and run the backend only.

## What this is

- A Django project that stores government services and exposes REST APIs to list/query services and a chat endpoint that integrates with an AI provider.
- Includes a CSV importer (`import_services`) to bulk-load service data.

## Requirements

- Python 3.10 or newer
- Git
- An OpenAI API key (if you want chat/AI integration)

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

At minimum set `OPENAI_API_KEY` (if using chat) and confirm `DJANGO_SETTINGS_MODULE=backend.settings`.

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

## API endpoints

- Services: `GET /api/services/` and related REST endpoints.
- Chat: `POST /api/chat/` — accepts a JSON payload like `{ "message": "How do I apply for a passport?" }` and returns a reply. This may require `OPENAI_API_KEY`.

## Project layout (relevant parts)

```
ai-gov-guide/
├── backend/            # Django project configuration (settings, URLs, WSGI/ASGI)
├── services/           # Django app with models, serializers, views, management commands
├── chat/               # Chat app (chat endpoint + models/views)
├── manage.py
├── requirements.txt
├── services.csv        # Sample data for import
└── db.sqlite3          # SQLite database (development)
```

## Notes & next steps

- This repository no longer contains a frontend. If you need a UI, provide a separate frontend project and configure it to call the backend APIs.
- Consider switching from SQLite to Postgres for production deployments.
- Ensure `DEBUG=False` and proper `ALLOWED_HOSTS` in production.

If you'd like, I can also:

- Commit this README change and create a small `RELEASE_NOTES.md` explaining that the frontend was removed.
- Add CI checks to run `python manage.py test` on push.

---

If you want any wording changed or additional instructions (Docker, deployment notes, or example requests), tell me which and I'll update the README.
# AI Government Service Guide

A full-stack app that helps people figure out how to apply for government services. You can search through a database of services and chat with an AI that explains the steps.

## What's in here?

- A React frontend where you can type questions like "How do I get a passport?" and get answers
- A Django backend that stores all the government services
- An OpenAI integration that actually understands your questions (ish)
- A simple CSV importer so you can load service data in bulk

Pretty straightforward stuff.

## How to get it running

### What you need first
- Node.js (16 or newer)
- Python (3.10 or newer)
- Git
- An OpenAI API key (grab one from [platform.openai.com](https://platform.openai.com) - you'll need a paid account)

### Backend setup

```powershell
# Clone the repo
git clone <repo-url>
cd ai-gov-guide

# Create and activate virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
Copy-Item .envexample .env
# Edit .env and add your OPENAI_API_KEY
notepad .env

# Run migrations and import sample data
python manage.py migrate
python manage.py import_services services.csv

# Start the Django server
python manage.py runserver
```

The backend will be available at `http://127.0.0.1:8000`.

### Frontend setup

Open another terminal:

```powershell
cd frontend
npm install
npm start
```

React will open your browser at `http://localhost:3000` automatically.

## Folder layout

Here's what's where:

```
ai-gov-guide/
├── backend/                 # Django project config
│   ├── settings.py         # Database, apps, middleware
│   ├── urls.py            # Routes
│   ├── wsgi.py            # Server stuff
│   └── asgi.py            # Also server stuff
├── services/              # The main Django app
│   ├── models.py          # Where we define the Service model
│   ├── views.py           # The REST API endpoints
│   ├── serializers.py     # Converts data to/from JSON
│   ├── admin.py           # Django admin interface
│   └── management/commands/
│       └── import_services.py  # Command to load CSV data
├── chat/                  # AI chat app
│   ├── views.py           # The /api/chat/ endpoint
│   └── models.py          # (empty for now)
├── frontend/              # React stuff
│   ├── src/
│   │   ├── App.js         # Main component, handles state
│   │   ├── api.js         # Calls the backend
│   │   ├── components/
│   │   │   ├── ChatWindow.jsx    # Displays messages
│   │   │   ├── InputBox.jsx      # Where you type
│   │   │   └── Message.jsx       # Individual message bubble
│   │   ├── index.js       # React startup
│   │   └── index.css      # Styling
│   ├── package.json       # npm dependencies
│   └── public/            # Static files
├── db.sqlite3            # SQLite database
├── manage.py             # Django CLI
├── services.csv          # Sample data
├── requirements.txt      # Python dependencies
├── .envexample          # Environment template
├── .gitignore           # What to ignore in git
└── README.md            # This file
```

## Using it

### The chat

1. Go to `http://localhost:3000`
2. Type something like "How do I get a passport?"
3. Click Send
4. Wait for the dots to finish bouncing
5. Read the answer

### The Django admin

Wanna add/edit services manually? Make a superuser:

```powershell
python manage.py createsuperuser
```

Then open `http://127.0.0.1:8000/admin/` and log in.

## The APIs

### Services endpoint

`http://127.0.0.1:8000/api/services/`

You can GET, POST, PUT, PATCH, DELETE services. Pretty standard REST stuff.

```bash
# Get all services
curl http://127.0.0.1:8000/api/services/
```

### Chat endpoint

`POST http://127.0.0.1:8000/api/chat/`

Send it a JSON message:
```json
{
  "message": "How do I apply for a passport?"
}
```

You get back:
```json
{
  "reply": "Here's how you apply..."
}
```

## Loading service data

Got a CSV file with services? Run this:

```powershell
python manage.py import_services services.csv
```

It expects columns like: `name,category,description,steps,documents,fees,processing_time,eligibility`

We have a sample `services.csv` in the project root with Kenyan government services if you wanna test it.

## Setup stuff\n\n### The .env file\n\nCopy `.envexample` to `.env` and fill in your stuff:

```
DJANGO_SETTINGS_MODULE=backend.settings
DEBUG=True                          # False in production
OPENAI_API_KEY=sk-...              # Your key
ALLOWED_HOSTS=127.0.0.1,localhost  # Prod hosts go here
```

### Change the backend URL in React

If your backend isn't at localhost:8000, edit `frontend/src/api.js`:

```javascript
const BASE_URL = "http://your-backend-url/api/chat/";
```

## Things that could be better\n\n- The chat search is pretty dumb (just looks at first keyword). Could use semantic search or embeddings.\n- Database is SQLite. Use Postgres if you're deploying.\n- No authentication yet. If you want to lock it down, add JWT or something.\n- Styling is basic. Tailwind would make it look nicer.\n- Chat responses sometimes have `***` in them. Should parse markdown properly.\n- Error handling could be better.\n- Might want to cache stuff with Redis.\n- Tests would be good to have.

## Testing\n\nBackend:\n```powershell\npython manage.py test\n```\n\nFrontend:\n```powershell\ncd frontend\nnpm test\n```

## Deploying this thing\n\n### Backend (Heroku, AWS, etc.)\n\n1. Set up your env vars\n2. Add gunicorn: `pip install gunicorn`\n3. Make sure `DEBUG = False`\n4. Use Postgres instead of SQLite\n5. Run it with: `gunicorn backend.wsgi`\n\n### Frontend (Vercel, Netlify, wherever)\n\n1. Build it: `npm run build` inside the frontend folder\n2. Deploy the `build` folder\n3. Set the backend URL as an env var during build

## Contributing\n\nWanna help out? Cool:\n\n1. Fork it\n2. Make a branch: `git checkout -b feature/whatever`\n3. Make your changes\n4. Commit: `git commit -am \"Add stuff\"`\n5. Push: `git push origin feature/whatever`\n6. Open a PR\n\nTry to include tests and follow what's already there.
