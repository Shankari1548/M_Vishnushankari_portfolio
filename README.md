# Vishnushankari_portfolio

## Run locally

The contact form uses a small Flask backend and stores submissions in a local SQLite database.

1. Install Python 3.9 or newer.
2. Install the dependency with `python -m pip install -r requirements.txt`.
3. Start the app with `python app.py`.
4. Open http://127.0.0.1:5000.

Messages are saved to `instance/contact_messages.sqlite3`. The server does not email submissions; check the SQLite database to read them. Set `CONTACT_DATABASE` to change the database path.