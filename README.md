# Daily Grind — Coffee Rating App

A responsive coffee community voting app built for the VirtualWorks Full Stack Development Task 3. Browse six coffee choices, search the menu, sort by popularity or name, and cast votes. Votes are stored in SQLite, so they remain available after the server restarts.

## Highlights
- Warm, editorial UI with responsive layouts for desktop, tablet and mobile.
- Search coffees by name and sort by most loved or A–Z.
- Live total-vote summary and clear feedback after voting.
- Accessible labels, keyboard focus states and reduced-motion support.
- Flask JSON API backed by SQLite.
- Atomic vote increments using one SQL UPDATE, preventing lost votes during concurrent requests.
- Persistent data across restarts; seed data is inserted only when missing.

## Tech stack
Python 3.10+, Flask, SQLite, HTML5, CSS3 and vanilla JavaScript (Fetch API).

## Run locally

### Windows (PowerShell)
```powershell
cd starter
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

### macOS / Linux
```bash
cd starter
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## API
| Method | Endpoint | Description |
|---|---|---|
| GET | `/items` | Returns coffees ordered by votes descending, then name. |
| POST | `/items/<id>/vote` | Atomically adds one vote and returns the saved item. Unknown IDs return 404. |

## Verify concurrent voting
Keep Flask running. From the project root, run:
```bash
python check_votes.py
python check_votes.py --after-restart
```
The checker sends simultaneous votes and verifies that every vote is counted, unknown IDs return 404, and saved votes remain available after restart. To reset, stop the server and delete `starter/coffee.db`; it is recreated on launch.

## Project structure
```text
starter/
  app.py
  schema.sql
  requirements.txt
  static/
    index.html
    style.css
    app.js
    icons/
check_votes.py
atomic_updates.md
coffees.json
```

## Implementation note
The vote route uses `UPDATE items SET votes = votes + 1 WHERE id = ?`. SQLite performs the increment atomically, so concurrent requests cannot overwrite one another. The frontend uses the vote count returned by the server rather than guessing locally.

## Credits
Coffee icon SVG files, starter schema, task checker and task brief were supplied in the VirtualWorks Task 3 starter package. The Daily Grind interface, styling and frontend interactions were completed for this submission.
