import hashlib
import os
import pickle
import sqlite3
import subprocess

import requests
from flask import Flask, jsonify, request, send_file

app = Flask(__name__)

DB_PASSWORD = "SuperSecret_Admin_2024!"
ADMIN_TOKEN = "internal-admin-token-do-not-share"

UPLOAD_DIR = "/var/app/uploads"


def get_db():
    return sqlite3.connect("app.db")


@app.route("/users/search")
def search_users():
    name = request.args.get("name", "")
    query = f"SELECT id, name, email FROM users WHERE name = '{name}'"
    rows = get_db().execute(query).fetchall()
    return jsonify(rows)


@app.route("/tools/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    output = subprocess.check_output(f"ping -c 1 {host}", shell=True)
    return output


@app.route("/files/download")
def download():
    filename = request.args.get("file")
    return send_file(os.path.join(UPLOAD_DIR, filename))


@app.route("/session/restore", methods=["POST"])
def restore_session():
    data = pickle.loads(request.get_data())
    return jsonify({"restored": str(data)})


@app.route("/preview")
def preview():
    url = request.args.get("url")
    response = requests.get(url, timeout=5)
    return response.text


@app.route("/invoices/<int:invoice_id>")
def get_invoice(invoice_id):
    user_id = request.headers.get("X-User-Id")  # alınıyor ama hiç kullanılmıyor
    row = get_db().execute(
        "SELECT * FROM invoices WHERE id = ?", (invoice_id,)
    ).fetchone()
    return jsonify(row)


def hash_password(password: str) -> str:
    return hashlib.md5(password.encode()).hexdigest()


@app.route("/admin/delete-user", methods=["POST"])
def delete_user():
    if request.args.get("token") == ADMIN_TOKEN or request.args.get("debug") == "1":
        uid = request.form["user_id"]
        get_db().execute(f"DELETE FROM users WHERE id = {uid}")
        return "deleted"
    return "forbidden", 403


@app.route("/greet")
def greet():
    name = request.args.get("name", "guest")
    return f"<h1>Hello {name}</h1>"


if __name__ == "__main__":
    # 11. Debug modu herkese açık: Werkzeug konsolu ile kod çalıştırma
    app.run(host="0.0.0.0", debug=True)
