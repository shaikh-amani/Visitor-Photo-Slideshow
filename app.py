import os, uuid, sqlite3
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, send_from_directory
from werkzeug.utils import secure_filename

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")
DB_PATH = os.path.join(BASE_DIR, "visitors.db")
ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png", "webp"}
MAX_FILE_BYTES = 5 * 1024 * 1024
SLIDE_SECONDS = 7

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "local-development-key-change-me")
app.config["MAX_CONTENT_LENGTH"] = 25 * 1024 * 1024
os.makedirs(UPLOAD_DIR, exist_ok=True)

def db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with db() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS visitors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            name_key TEXT NOT NULL UNIQUE,
            created_at TEXT NOT NULL
        )""")
        conn.execute("""CREATE TABLE IF NOT EXISTS photos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            visitor_id INTEGER NOT NULL,
            filename TEXT NOT NULL,
            uploaded_at TEXT NOT NULL,
            FOREIGN KEY(visitor_id) REFERENCES visitors(id)
        )""")

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():
    name = request.form.get("name", "").strip()
    consent = request.form.get("consent")
    uploads = request.files.getlist("photos")
    if not name:
        flash("Please enter your name.")
        return redirect(url_for("index"))
    if consent != "yes":
        flash("Please give consent before displaying your photos.")
        return redirect(url_for("index"))
    uploads = [f for f in uploads if f and f.filename]
    if not uploads:
        flash("Choose at least one photo.")
        return redirect(url_for("index"))

    name_key = " ".join(name.casefold().split())
    with db() as conn:
        row = conn.execute("SELECT id FROM visitors WHERE name_key=?", (name_key,)).fetchone()
        if row:
            visitor_id = row["id"]
        else:
            cur = conn.execute("INSERT INTO visitors(name,name_key,created_at) VALUES(?,?,?)",
                               (name, name_key, datetime.utcnow().isoformat()))
            visitor_id = cur.lastrowid

        saved = 0
        for f in uploads:
            if not allowed_file(f.filename):
                flash(f"Skipped {secure_filename(f.filename)}: unsupported file type.")
                continue
            data = f.read(MAX_FILE_BYTES + 1)
            if len(data) > MAX_FILE_BYTES:
                flash(f"Skipped {secure_filename(f.filename)}: file exceeds 5 MB.")
                continue
            if not data:
                continue
            # Random server-side filename avoids collisions and hides the original filename.
            ext = f.filename.rsplit(".", 1)[1].lower()
            stored = f"{uuid.uuid4().hex}.{ext}"
            with open(os.path.join(UPLOAD_DIR, stored), "wb") as out:
                out.write(data)
            conn.execute("INSERT INTO photos(visitor_id,filename,uploaded_at) VALUES(?,?,?)",
                         (visitor_id, stored, datetime.utcnow().isoformat()))
            saved += 1
    if saved:
        flash(f"{saved} photo(s) uploaded. Your slideshow is ready.")
        return redirect(url_for("slideshow", visitor_id=visitor_id))
    flash("No photos were accepted. Use JPG, PNG or WEBP files up to 5 MB each.")
    return redirect(url_for("index"))

@app.route("/slideshow")
def slideshow():
    return render_template("slideshow.html", seconds=SLIDE_SECONDS)

@app.route("/api/slides")
def slides():
    visitor_id = request.args.get("visitor_id", type=int)
    if visitor_id:
        rows = db().execute("""SELECT photos.filename, visitors.name FROM photos
            JOIN visitors ON visitors.id=photos.visitor_id
            WHERE visitors.id=? ORDER BY photos.id DESC""", (visitor_id,)).fetchall()
    else:
        rows = db().execute("""SELECT photos.filename, visitors.name FROM photos
            JOIN visitors ON visitors.id=photos.visitor_id
            ORDER BY photos.id DESC LIMIT 100""").fetchall()
    return jsonify([{"url": url_for("uploaded_file", filename=r["filename"]), "name": r["name"]} for r in rows])

@app.route("/display")
def display():
    return render_template("display.html", seconds=SLIDE_SECONDS)

@app.route("/uploads/<path:filename>")
def uploaded_file(filename):
    return send_from_directory(UPLOAD_DIR, filename)

@app.route("/health")
def health():
    return jsonify(status="ok")

if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=True)
