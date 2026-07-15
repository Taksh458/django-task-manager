# Django Task Manager

A portfolio-ready Django application that combines web development and quality assurance. Users can create tasks, change their status, filter the list, and safely delete records. The repository includes automated tests for the key functional, validation, persistence, ordering, and negative scenarios.

## Portfolio evidence

- Five core workflows: create, list, filter, complete/reopen, and delete
- Server-side validation for empty titles
- Safe `404` behaviour for invalid task IDs
- Database persistence with SQLite
- Twelve automated test methods reflecting the documented QA coverage

## Technology

Python · Django · SQLite · HTML · CSS · Django TestCase

## Run locally

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

## Run tests

```bash
python manage.py test
```

## Suggested screenshots

After running the app, add your own screenshots to `docs/images/`:

1. Task dashboard with several statuses
2. Validation message for an empty title
3. Filtered completed-task view
4. Successful test output

## Honesty note

This is a clean portfolio reconstruction based on the task-manager project described in Takshil Sanghvi's portfolio. Replace screenshots and deployment links only with results you have personally run and verified.

## Licence

MIT
