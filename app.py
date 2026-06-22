from flask import Flask, render_template, request, redirect, session
import sqlite3
from datetime import datetime

app = Flask(__name__)
app.secret_key = "smartparkingsecret"

TOTAL_SLOTS = 20


# ---------------- DATABASE ---------------- #

def connect_db():
    conn = sqlite3.connect("parking.db", timeout=10)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():

    conn = connect_db()
    cur = conn.cursor()

    # Users Table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
    )
    """)

    # Active Vehicles
    cur.execute("""
    CREATE TABLE IF NOT EXISTS vehicles(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        vehicle_number TEXT UNIQUE,
        owner_name TEXT,
        vehicle_type TEXT,
        slot_number INTEGER,
        entry_time TEXT
    )
    """)

    # Vehicle History
    cur.execute("""
    CREATE TABLE IF NOT EXISTS history(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        vehicle_number TEXT,
        owner_name TEXT,
        vehicle_type TEXT,
        slot_number INTEGER,
        entry_time TEXT,
        exit_time TEXT,
        fee INTEGER
    )
    """)

    conn.commit()
    conn.close()


init_db()


# ---------------- LOGIN ---------------- #

@app.route("/")
def home():
    return render_template("login.html")


@app.route("/signup")
def signup():
    return render_template("signup.html")


@app.route("/register", methods=["POST"])
def register():

    username = request.form["username"]
    password = request.form["password"]

    conn = connect_db()

    try:

        conn.execute("""
        INSERT INTO users(username,password)
        VALUES(?,?)
        """, (username, password))

        conn.commit()

    except sqlite3.IntegrityError:

        conn.close()
        return "Username already exists"

    conn.close()

    return redirect("/")


@app.route("/login", methods=["POST"])
def login():

    username = request.form["username"]
    password = request.form["password"]

    conn = connect_db()

    user = conn.execute("""
    SELECT * FROM users
    WHERE username=? AND password=?
    """, (username, password)).fetchone()

    conn.close()

    if user:
        session["user"] = username
        return redirect("/dashboard")

    return "Invalid Username or Password"


@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")


# ---------------- DASHBOARD ---------------- #

@app.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect("/")

    conn = connect_db()

    vehicles = conn.execute(
        "SELECT * FROM vehicles"
    ).fetchall()

    occupied = len(vehicles)

    available = TOTAL_SLOTS - occupied

    revenue = conn.execute("""
    SELECT SUM(fee) as total_fee
    FROM history
    """).fetchone()

    total_revenue = revenue["total_fee"] or 0

    conn.close()

    return render_template(
        "dashboard.html",
        total=TOTAL_SLOTS,
        occupied=occupied,
        available=available,
        revenue=total_revenue
    )

@app.route("/layout")
def layout():

    if "user" not in session:
        return redirect("/")

    conn = connect_db()

    occupied_slots = conn.execute(
        "SELECT slot_number FROM vehicles"
    ).fetchall()

    occupied = [s["slot_number"] for s in occupied_slots]

    slots = []

    for i in range(1, TOTAL_SLOTS + 1):
        slots.append({
            "number": i,
            "occupied": i in occupied
        })

    conn.close()

    return render_template(
        "parking_layout.html",
        slots=slots
    )
# ---------------- PARK VEHICLE ---------------- #
@app.route("/park")
def park_page():

    if "user" not in session:
        return redirect("/")

    return render_template("park_vehicle.html")
@app.route("/park_vehicle", methods=["POST"])
def park_vehicle():

    if "user" not in session:
        return redirect("/")

    vehicle = request.form["vehicle"]
    owner = request.form["owner"]
    vtype = request.form["type"]

    conn = connect_db()

    slots = conn.execute(
        "SELECT slot_number FROM vehicles"
    ).fetchall()

    used_slots = [s["slot_number"] for s in slots]

    if len(used_slots) >= TOTAL_SLOTS:
        conn.close()
        return "Parking Full"

    slot = 1

    while slot in used_slots:
        slot += 1

    entry_time = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    try:

        conn.execute("""
        INSERT INTO vehicles(
            vehicle_number,
            owner_name,
            vehicle_type,
            slot_number,
            entry_time
        )
        VALUES(?,?,?,?,?)
        """,
        (
            vehicle,
            owner,
            vtype,
            slot,
            entry_time
        ))

        conn.commit()

    except sqlite3.IntegrityError:

        conn.close()
        return "Vehicle already parked"

    conn.close()

    return redirect("/vehicles")

# ---------------- VIEW VEHICLES ---------------- #

@app.route("/vehicles")
def vehicles():

    if "user" not in session:
        return redirect("/")

    conn = connect_db()

    data = conn.execute("""
    SELECT * FROM vehicles
    """).fetchall()

    conn.close()

    return render_template(
        "slots.html",
        vehicles=data
    )


# ---------------- EXIT VEHICLE ---------------- #

@app.route("/exit")
def exit_page():

    if "user" not in session:
        return redirect("/")

    conn = connect_db()

    data = conn.execute("""
    SELECT * FROM vehicles
    """).fetchall()

    conn.close()

    return render_template(
        "exit_vehicle.html",
        vehicles=data
    )


@app.route("/exit_vehicle/<vehicle>")
def exit_vehicle(vehicle):

    if "user" not in session:
        return redirect("/")

    conn = connect_db()

    data = conn.execute("""
    SELECT * FROM vehicles
    WHERE vehicle_number=?
    """, (vehicle,)).fetchone()

    if not data:
        return redirect("/exit")

    entry_time = datetime.strptime(
        data["entry_time"],
        "%Y-%m-%d %H:%M:%S"
    )

    exit_time = datetime.now()

    hours = max(
        1,
        int((exit_time - entry_time).seconds / 3600)
    )

    fee = hours * 20

    conn.execute("""
    INSERT INTO history(
        vehicle_number,
        owner_name,
        vehicle_type,
        slot_number,
        entry_time,
        exit_time,
        fee
    )
    VALUES(?,?,?,?,?,?,?)
    """,
    (
        data["vehicle_number"],
        data["owner_name"],
        data["vehicle_type"],
        data["slot_number"],
        data["entry_time"],
        exit_time.strftime("%Y-%m-%d %H:%M:%S"),
        fee
    ))

    conn.execute("""
    DELETE FROM vehicles
    WHERE vehicle_number=?
    """, (vehicle,))

    conn.commit()
    conn.close()

    return redirect("/history")


# ---------------- HISTORY ---------------- #

@app.route("/history")
def history():

    if "user" not in session:
        return redirect("/")

    conn = connect_db()

    data = conn.execute("""
    SELECT * FROM history
    ORDER BY id DESC
    """).fetchall()

    conn.close()

    return render_template(
        "history.html",
        history=data
    )


# ---------------- RUN APP ---------------- #

if __name__ == "__main__":
    app.run(debug=True)