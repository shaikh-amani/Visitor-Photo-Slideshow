# Visitor Photo Slideshow

A small Flask application for a visitor welcome slideshow. Visitors enter their name, explicitly consent, and upload photos. Accepted photos are added to a rotating shared display. Returning visitors are matched using a normalized version of the name, so their new and earlier photos appear together in the visitor-specific slideshow.

## Tech stack
- Python 3 and Flask
- SQLite database
- HTML, CSS and vanilla JavaScript
- Local filesystem for uploaded images

## Requirements
Python 3.10 or newer.

## Setup and run
```bash
# 1. Create and activate a virtual environment
python -m venv .venv
# Windows PowerShell:
.venv\\Scripts\\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

# 2. Install packages
pip install -r requirements.txt

# 3. Optional: copy .env.example to .env and set SECRET_KEY
# The app uses a local development fallback if SECRET_KEY is not set.

# 4. Start the application
python app.py
```
Open http://127.0.0.1:5000 to upload. Open http://127.0.0.1:5000/display on the TV or computer used as the shared display.

## How it works
1. The visitor supplies a name, selects image files and checks the consent box.
2. The server validates extensions and limits each file to 5 MB.
3. A normalized name key finds an existing visitor record or creates one.
4. Each accepted image is stored with a random server-generated filename.
5. The visitor's previous and newly uploaded photos are returned by `/api/slides?visitor_id=ID`; the shared display polls `/api/slides` and rotates through recent uploads every seven seconds.

## Important limitations
This is an educational local prototype, not a production deployment. It does not include authentication for the public display, automated deletion/retention controls, malware scanning, image-content verification, cloud storage, or strong identity verification. A matching name is not proof that two uploads belong to the same person. See `ASSUMPTIONS.md` and `ARCHITECTURE.md`.

## Tests
See `TEST_PLAN.md`. Run automated checks with:
```bash
pytest
```

## Deployment
No public deployment is configured. Deploy only after adding production security controls, HTTPS, private storage, access controls and a clear photo-retention policy.
