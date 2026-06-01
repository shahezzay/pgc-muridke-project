from flask import Flask, request, jsonify, render_template, redirect, url_for, session
from flask_cors import CORS
from database import init_db, save_submission, get_all_submissions, delete_submission
import os
 
app = Flask(__name__)
app.secret_key = "pgc_muridke_secret_2026"
CORS(app)
 
init_db()
 
# ─────────────────────────────────────────
#  FRONTEND PAGES
# ─────────────────────────────────────────
@app.route("/")
def index():
    return render_template("index.html")
 
@app.route("/home")
def home():
    return render_template("home.html")
 
@app.route("/programs")
def programs():
    return render_template("programs.html")
 
@app.route("/faculty")
def faculty():
    return render_template("faculty.html")
 
@app.route("/contact")
def contact():
    return render_template("contact.html")
 
 
# ─────────────────────────────────────────
#  CONTACT FORM API
# ─────────────────────────────────────────
@app.route("/submit", methods=["POST"])
def submit_form():
    try:
        data = request.get_json()
        name    = data.get("name", "").strip()
        email   = data.get("email", "").strip()
        program = data.get("program", "").strip()
        message = data.get("message", "").strip()
 
        if not name or not email or not message:
            return jsonify({"success": False, "error": "Name, email aur message zaroori hain"}), 400
 
        save_submission(name, email, program, message)
        return jsonify({"success": True, "message": "Aapka message mil gaya!"}), 200
 
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500
 
 
# ─────────────────────────────────────────
#  ADMIN LOGIN / LOGOUT
# ─────────────────────────────────────────
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "pgc2026"
 
@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    error = None
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session["admin"] = True
            return redirect(url_for("admin_panel"))
        else:
            error = "Username ya password galat hai!"
    return render_template("login.html", error=error)
 
@app.route("/admin/logout")
def admin_logout():
    session.pop("admin", None)
    return redirect(url_for("admin_login"))
 
 
# ─────────────────────────────────────────
#  ADMIN PANEL — counting Python mein
# ─────────────────────────────────────────
@app.route("/admin")
def admin_panel():
    if not session.get("admin"):
        return redirect(url_for("admin_login"))
 
    submissions = get_all_submissions()
 
    # Program counts — Python mein karo, Jinja2 mein nahi
    total     = len(submissions)
    cs_count  = sum(1 for s in submissions if s.get("program") and "Computer" in s["program"])
    eng_count = sum(1 for s in submissions if s.get("program") and "English" in s["program"])
    zoo_count = sum(1 for s in submissions if s.get("program") and "Zoology" in s["program"])
 
    return render_template("admin.html",
        submissions=submissions,
        total=total,
        cs_count=cs_count,
        eng_count=eng_count,
        zoo_count=zoo_count
    )
 
 
# ─────────────────────────────────────────
#  DELETE SUBMISSION
# ─────────────────────────────────────────
@app.route("/admin/delete/<int:sub_id>", methods=["POST"])
def delete_sub(sub_id):
    if not session.get("admin"):
        return redirect(url_for("admin_login"))
    delete_submission(sub_id)
    return redirect(url_for("admin_panel"))
 
 
if __name__ == "__main__":
    app.run(debug=True, port=5000)