from flask import Flask, render_template, request, redirect, session, url_for
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "supersecretkey"

# ---------- DATABASE ----------
def init_db():
    conn = sqlite3.connect("hospital.db")
    c = conn.cursor()

    c.execute("""CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT,
        role TEXT)""")

    c.execute("""CREATE TABLE IF NOT EXISTS patients (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        gender TEXT,
        phone TEXT,
        address TEXT)""")

    c.execute("""CREATE TABLE IF NOT EXISTS doctors (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        specialization TEXT,
        phone TEXT)""")

    c.execute("""CREATE TABLE IF NOT EXISTS appointments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_id INTEGER,
        doctor_id INTEGER,
        date TEXT,
        time TEXT)""")

    # Default Admin User
    hashed_pw = generate_password_hash("admin123")
    c.execute("INSERT OR IGNORE INTO users (id, username, password, role) VALUES (1,'admin',?, 'Admin')", (hashed_pw,))

    conn.commit()
    conn.close()

init_db()

# ---------- LOGIN ----------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect("hospital.db")
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE username=?", (username,))
        user = c.fetchone()
        conn.close()

        if user and check_password_hash(user[2], password):
            session["user"] = user[1]
            session["role"] = user[3]
            return redirect(url_for("dashboard"))
        else:
            return "Invalid login"

    return render_template("login.html")

# ---------- LOGOUT ----------
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

# ---------- DASHBOARD ----------
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))

    conn = sqlite3.connect("hospital.db")
    c = conn.cursor()

    c.execute("SELECT COUNT(*) FROM patients")
    patient_count = c.fetchone()[0]

    c.execute("SELECT COUNT(*) FROM doctors")
    doctor_count = c.fetchone()[0]

    c.execute("SELECT COUNT(*) FROM appointments")
    appointment_count = c.fetchone()[0]

    conn.close()

    return render_template("dashboard.html",
                           patients=patient_count,
                           doctors=doctor_count,
                           appointments=appointment_count)

# ---------- PATIENTS ----------
@app.route("/patients", methods=["GET", "POST"])
def patients():
    if "user" not in session:
        return redirect(url_for("login"))

    conn = sqlite3.connect("hospital.db")
    c = conn.cursor()

    if request.method == "POST":
        c.execute("INSERT INTO patients (name,age,gender,phone,address) VALUES (?,?,?,?,?)",
                  (request.form["name"],
                   request.form["age"],
                   request.form["gender"],
                   request.form["phone"],
                   request.form["address"]))
        conn.commit()

    c.execute("SELECT * FROM patients")
    data = c.fetchall()
    conn.close()

    return render_template("patients.html", patients=data)

# ---------- DOCTORS ----------
@app.route("/doctors", methods=["GET", "POST"])
def doctors():
    if "user" not in session:
        return redirect(url_for("login"))

    conn = sqlite3.connect("hospital.db")
    c = conn.cursor()

    if request.method == "POST":
        c.execute("INSERT INTO doctors (name,specialization,phone) VALUES (?,?,?)",
                  (request.form["name"],
                   request.form["specialization"],
                   request.form["phone"]))
        conn.commit()

    c.execute("SELECT * FROM doctors")
    data = c.fetchall()
    conn.close()

    return render_template("doctors.html", doctors=data)

# ---------- APPOINTMENTS ----------
@app.route("/appointments", methods=["GET", "POST"])
def appointments():
    if "user" not in session:
        return redirect(url_for("login"))

    conn = sqlite3.connect("hospital.db")
    c = conn.cursor()

    if request.method == "POST":
        c.execute("INSERT INTO appointments (patient_id,doctor_id,date,time) VALUES (?,?,?,?)",
                  (request.form["patient_id"],
                   request.form["doctor_id"],
                   request.form["date"],
                   request.form["time"]))
        conn.commit()

    c.execute("SELECT * FROM appointments")
    appointments = c.fetchall()

    c.execute("SELECT * FROM patients")
    patients = c.fetchall()

    c.execute("SELECT * FROM doctors")
    doctors = c.fetchall()

    conn.close()

    return render_template("appointments.html",
                           appointments=appointments,
                           patients=patients,
                           doctors=doctors)

if __name__ == "__main__":
    app.run(debug=True)