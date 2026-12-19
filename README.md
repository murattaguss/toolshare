# ToolShare

A small web app for lending and borrowing tools between neighbours. Users list the tools they own, other users reserve them for a time range, and both sides rate each other after the loan.

I built it for a database course, so most of the logic is in PostgreSQL rather than in Python. The FastAPI app mainly renders pages and calls the database.

## Database side

- 4 tables: `users`, `tools`, `reservations`, `ratings`, with foreign keys and CHECK constraints (status values, rating 1-5, `end_date >= start_date`)
- `tool_seq` sequence for tool IDs (starts at 1000)
- Indexes on tool name, category and reservation dates
- `v_available_tools` view for the search page
- Functions:
  - `check_tool_availability(tool_id, start, end)` checks whether a time range overlaps an active reservation
  - `calculate_trust_score(user_id)` averages a user's ratings
  - `get_user_activity_report(user_id)` walks through a user's reservations with a cursor and returns them as an activity report
- Triggers:
  - `trg_prevent_double_booking` rejects overlapping reservations for the same tool
  - `trg_update_user_trust_score` updates the rated user's score after each new rating
  - `trg_update_timestamp` keeps `last_updated` current

Everything is in [`schema.sql`](schema.sql), including sample data.

## Running it

Requires Python 3.10+ and PostgreSQL.

```bash
createdb toolshare
psql -d toolshare -f schema.sql

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

Open http://127.0.0.1:8000.

The connection string defaults to `postgresql+psycopg://postgres:postgres@localhost:5433/toolshare`. If your server uses a different port or password, set `DATABASE_URL`:

```bash
export DATABASE_URL="postgresql+psycopg://postgres:yourpassword@localhost:5432/toolshare"
```

`start.bat` lists the same steps for Windows.

## Demo accounts

| Username | Role |
|---|---|
| `admin` | admin |
| `ahmet_yilmaz`, `ayse_kaya`, ... | user |

## Known limitations

This was a course project focused on the database, so some parts are kept simple:

- Login only checks the username. Passwords are not verified, and the seed data stores placeholder hashes.
- Sessions are kept in memory, so restarting the server logs everyone out.

## Tech

Python, FastAPI, Jinja2, SQLAlchemy (raw SQL), PostgreSQL / PL/pgSQL

Developed with [Ömer Safa Akbulut](https://github.com/OmerSafaAkbulut).
