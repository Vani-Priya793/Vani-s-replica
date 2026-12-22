import os
from functools import wraps
from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from knowledge_base import PROFILE, answer_from_knowledge, draft_message

app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "local-dev-change-this-secret")
APP_PASSWORD = os.environ.get("APP_PASSWORD", "")

def login_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if APP_PASSWORD and not session.get("authenticated"):
            if request.path.startswith("/api/"):
                return jsonify({"error": "Please unlock the replica first."}), 401
            return redirect(url_for("home"))
        return fn(*args, **kwargs)
    return wrapper

@app.route("/", methods=["GET", "POST"])
def home():
    if not APP_PASSWORD or session.get("authenticated"):
        return render_template("index.html", needs_login=False)
    if request.method == "POST":
        if request.form.get("password", "") == APP_PASSWORD:
            session["authenticated"] = True
            return redirect(url_for("home"))
        return render_template("index.html", needs_login=True, login_error="That access code wasn't correct.")
    return render_template("index.html", needs_login=True)

@app.post("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))

@app.post("/api/chat")
@login_required
def chat():
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()
    if not message:
        return jsonify({"reply": "Type a question to get started."}), 400
    return jsonify({"reply": answer_from_knowledge(message)})

@app.post("/api/draft")
@login_required
def draft():
    data = request.get_json(silent=True) or {}
    purpose = (data.get("purpose") or "").strip()
    details = (data.get("details") or "").strip()
    tone = (data.get("tone") or "casual and friendly").strip()
    if not purpose:
        return jsonify({"draft": "Please add what the message is about."}), 400
    return jsonify({"draft": draft_message(purpose, details, tone)})

@app.get("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")), debug=False)
