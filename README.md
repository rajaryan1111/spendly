# Spendly

A Flask-based expense-tracking application scaffold with landing, registration and login pages.

**[Developer portfolio](https://raj-aryan-portfolio-nine.vercel.app/)** · No verified public project deployment.

## Current scope

- Flask routes render the landing, registration and login templates.
- Static assets and templates are organized separately.
- Logout, profile and expense create/edit/delete routes currently return placeholder responses; authentication and expense persistence are not implemented in these routes.

## Run locally

Requires Python and pip.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

Open [http://127.0.0.1:5001](http://127.0.0.1:5001). The development server runs in debug mode; do not expose it publicly.

## Repository structure

- [app.py](app.py) — Flask route definitions
- [templates/](templates/) — page templates
- [static/](static/) — frontend assets
- [database/](database/) — database-related files
- [requirements.txt](requirements.txt) — dependencies
