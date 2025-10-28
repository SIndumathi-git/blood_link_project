# Blood Link

## What is it
Blood Link is a Flask + MySQL web app that connects blood recipients with nearby donors.

## Tech stack
- Python (Flask)
- MySQL (or SQLite for demo)
- HTML/CSS (templates + static/style.css)

## Run locally
1. Install dependencies:
   pip install -r requirements.txt
2. Start app:
   python app.py
3. Open in browser:
   http://bloodlink.local:5001/   (or http://127.0.0.1:5001/)

## Notes
- If deleting a donor/recipient that has matches, the app removes related matches first.
- To deploy online, use a remote DB or replace MySQL with SQLite (see code comments).
- Due to foreign key constraints between `matches` and `donors`/`recipients`, deleting a donor/recipient removes its matches first to avoid integrity errors.


## Contacts
Team: Chinmayi B, Soleha Sneghal, Srinidhi
