# MindMate Project Structure

This repository is now split into two parts:

- `frontend/` — your HTML and CSS app files
- `backend/` — Flask server, Firestore integration, and seeder script

## Setup

1. Install backend dependencies:

```bash
python -m pip install -r backend/requirements.txt
```

2. Create a Firebase project and download a service account JSON file.

3. Set the environment variable for the service account:

```powershell
$env:GOOGLE_APPLICATION_CREDENTIALS = "C:\path\to\service-account.json"
```

4. Seed Firestore collections:

```powershell
python backend/firestore_seeder.py
```

5. Run the backend from the project root:

```powershell
python backend/app.py
```

## Available Firestore collections

- `users`
- `mood_entries`
- `journal_entries`

## Firestore schema design

### `users`
- `name`: string
- `email`: string
- `created_at`: string (ISO 8601 UTC)

### `mood_entries`
- `user_id`: string
- `mood`: string
- `notes`: string
- `created_at`: string (ISO 8601 UTC)

### `journal_entries`
- `user_id`: string
- `title`: string
- `content`: string
- `created_at`: string (ISO 8601 UTC)

## REST API endpoints

- `GET /api/moods`
- `POST /api/moods`
- `GET /api/journals`
- `POST /api/journals`
- `GET /api/users/<user_id>`
- `POST /api/users/<user_id>`

## Notes

- The Flask app serves files from the `frontend/` directory.
- The `frontend/` directory now contains all `.html` files and `style.css`.
- Firestore collections are created automatically when the seeder inserts documents.
