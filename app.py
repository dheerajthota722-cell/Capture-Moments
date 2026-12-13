from datetime import datetime, date
import os
import sqlite3
from functools import wraps
from werkzeug.security import generate_password_hash, check_password_hash
from flask import Flask, render_template, request, redirect, url_for, flash, session

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-only-change-this-secret-key")
DATABASE = os.environ.get("DATABASE_PATH", os.path.join(os.path.dirname(__file__), "capturemoments.db"))

def get_db():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection

def init_db():
    with get_db() as db:
        db.execute("""CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL
        )""")

init_db()

def login_required(role=None):
    def decorator(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            if not session.get("user_id"):
                flash("Please log in to continue.", "error")
                return redirect(url_for("login_choice"))
            if role and session.get("role") != role:
                flash("Please use the correct account type to access this page.", "error")
                return redirect(url_for("login_choice"))
            return view(*args, **kwargs)
        return wrapped
    return decorator

# Demonstration profiles only. These are sample listings, not verified businesses.
photographers = [
    {
        "id": 1, "name": "Arjun Photography", "email": "photographer1@capturemoments.demo", "area": "Anantapur",
        "rating": 4.8, "reviews": 42, "experience": "5 years",
        "about": "Wedding, portrait and event photography with a focus on natural moments.",
        "photo": "https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=600&h=600&fit=crop",
        "portfolio": ["https://images.unsplash.com/photo-1519741497674-611481863552?w=900", "https://images.unsplash.com/photo-1511285560929-80b456fea0bc?w=900", "https://images.unsplash.com/photo-1511988617509-a57c8a288659?w=900"],
        "services": {"Wedding": 25000, "Birthday": 5000, "Engagement": 10000, "Portrait": 2000},
        "slots": [{"date": "2027-01-10", "start": "09:00", "end": "12:00", "available": True}, {"date": "2027-01-10", "start": "14:00", "end": "17:00", "available": True}, {"date": "2027-01-11", "start": "10:00", "end": "13:00", "available": True}]
    },
    {
        "id": 2, "name": "Moments Studio", "email": "photographer2@capturemoments.demo", "area": "Tadipatri",
        "rating": 4.6, "reviews": 28, "experience": "3 years",
        "about": "Creative event and family photography for joyful celebrations.",
        "photo": "https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=600&h=600&fit=crop",
        "portfolio": ["https://images.unsplash.com/photo-1492691527719-9d1e07e534b4?w=900", "https://images.unsplash.com/photo-1507504031003-b417219a0e4b?w=900"],
        "services": {"Wedding": 22000, "Birthday": 4500, "Engagement": 9000, "Portrait": 1800},
        "slots": [{"date": "2027-01-10", "start": "09:00", "end": "11:00", "available": True}, {"date": "2027-01-12", "start": "13:00", "end": "16:00", "available": True}]
    },
    {
        "id": 3, "name": "Creative Frames", "email": "photographer3@capturemoments.demo", "area": "Bengaluru",
        "rating": 4.7, "reviews": 35, "experience": "4 years",
        "about": "Lifestyle, candid portraits and modern celebration photography.",
        "photo": "https://images.unsplash.com/photo-1531123897727-8f129e1688ce?w=600&h=600&fit=crop",
        "portfolio": ["https://images.unsplash.com/photo-1520857014576-2c4f4c972b57?w=900", "https://images.unsplash.com/photo-1537633552985-df8429e8048b?w=900"],
        "services": {"Wedding": 28000, "Birthday": 6000, "Engagement": 12000, "Portrait": 2500},
        "slots": [{"date": "2027-01-13", "start": "10:00", "end": "13:00", "available": True}, {"date": "2027-01-14", "start": "15:00", "end": "18:00", "available": True}]
    },
    {
        "id": 4, "name": "Pixel Stories", "email": "photographer4@capturemoments.demo", "area": "Hyderabad",
        "rating": 4.9, "reviews": 56, "experience": "6 years",
        "about": "Story-led wedding, event and portrait photography.",
        "photo": "https://images.unsplash.com/photo-1524504388940-b1c1722653e1?w=600&h=600&fit=crop",
        "portfolio": ["https://images.unsplash.com/photo-1519225421980-715cb0215aed?w=900", "https://images.unsplash.com/photo-1532712938310-34cb3982ef74?w=900"],
        "services": {"Wedding": 32000, "Birthday": 7000, "Engagement": 14000, "Portrait": 3000},
        "slots": [{"date": "2027-01-15", "start": "09:00", "end": "12:00", "available": True}, {"date": "2027-01-16", "start": "14:00", "end": "17:00", "available": True}]
    },
    {
        "id": 5, "name": "Dream Capture Studio", "email": "photographer5@capturemoments.demo", "area": "Kurnool",
        "rating": 4.5, "reviews": 21, "experience": "2 years",
        "about": "Warm family portraits, birthdays and small event coverage.",
        "photo": "https://images.unsplash.com/photo-1544005313-94ddf0286df2?w=600&h=600&fit=crop",
        "portfolio": ["https://images.unsplash.com/photo-1511895426328-dc8714191300?w=900", "https://images.unsplash.com/photo-1511988617509-a57c8a288659?w=900"],
        "services": {"Wedding": 20000, "Birthday": 4000, "Engagement": 8000, "Portrait": 1500},
        "slots": [{"date": "2027-01-17", "start": "10:00", "end": "13:00", "available": True}, {"date": "2027-01-18", "start": "15:00", "end": "18:00", "available": True}]
    },
    {
        "id": 6, "name": "Golden Lens Photography", "email": "photographer6@capturemoments.demo", "area": "Vijayawada",
        "rating": 4.7, "reviews": 31, "experience": "4 years",
        "about": "Bright, colorful photography for weddings and special occasions.",
        "photo": "https://images.unsplash.com/photo-1508214751196-bcfd4ca60f91?w=600&h=600&fit=crop",
        "portfolio": ["https://images.unsplash.com/photo-1464366400600-7168b8af9bc3?w=900", "https://images.unsplash.com/photo-1519741497674-611481863552?w=900"],
        "services": {"Wedding": 26000, "Birthday": 5500, "Engagement": 11000, "Portrait": 2200},
        "slots": [{"date": "2027-01-19", "start": "09:00", "end": "12:00", "available": True}, {"date": "2027-01-20", "start": "13:00", "end": "16:00", "available": True}]
    }
]

bookings = []
next_booking_id = 1


def get_photographer(photographer_id):
    return next((p for p in photographers if p["id"] == photographer_id), None)


@app.route("/")
def index():
    if session.get("role") == "customer":
        return redirect(url_for("home"))
    if session.get("role") == "photographer":
        return redirect(url_for("photographer_dashboard", photographer_id=session["photographer_id"]))
    return redirect(url_for("login_choice"))

@app.route("/login")
def login_choice():
    return render_template("login_choice.html")

@app.route("/login/customer", methods=["GET", "POST"])
def customer_login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        with get_db() as db:
            customer = db.execute("SELECT * FROM customers WHERE email = ?", (email,)).fetchone()
        if customer and check_password_hash(customer["password_hash"], password):
            session.clear()
            session.update(user_id=customer["id"], name=customer["name"], email=customer["email"], role="customer")
            flash("Welcome back!", "success")
            return redirect(url_for("home"))
        flash("Incorrect email or password.", "error")
    return render_template("login.html", account_type="Customer", register=False)

@app.route("/register/customer", methods=["GET", "POST"])
def customer_register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        if not name or not email or len(password) < 8:
            flash("Enter your name, a valid email and a password with at least 8 characters.", "error")
            return render_template("register.html")
        try:
            with get_db() as db:
                cursor = db.execute("INSERT INTO customers(name,email,password_hash) VALUES(?,?,?)",
                    (name, email, generate_password_hash(password)))
                customer_id = cursor.lastrowid
            session.clear()
            session.update(user_id=customer_id, name=name, email=email, role="customer")
            flash("Your customer account has been created.", "success")
            return redirect(url_for("home"))
        except sqlite3.IntegrityError:
            flash("An account with this email already exists. Please log in.", "error")
    return render_template("register.html")

@app.route("/login/photographer", methods=["GET", "POST"])
def photographer_login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        photographer = next((p for p in photographers if p["email"] == email), None)
        if photographer and password == "Capture@123":
            session.clear()
            session.update(user_id=photographer["id"], photographer_id=photographer["id"],
                           name=photographer["name"], email=email, role="photographer")
            flash("Photographer login successful.", "success")
            return redirect(url_for("photographer_dashboard", photographer_id=photographer["id"]))
        flash("Incorrect photographer email or password.", "error")
    return render_template("login.html", account_type="Photographer", register=False)

@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("login_choice"))

@app.route("/discover")
@login_required("customer")
def home():
    mode = request.args.get("mode", "nearby").strip().lower()
    if mode not in ("nearby", "all"):
        mode = "nearby"
    area = request.args.get("area", "").strip()
    service = request.args.get("service", "").strip()

    if mode == "nearby":
        results = [p for p in photographers if area.lower() in p["area"].lower()] if area else []
    else:
        results = photographers[:]

    if service:
        results = [p for p in results if service in p["services"]]
    results.sort(key=lambda p: not any(slot["available"] for slot in p["slots"]))
    return render_template("home.html", photographers=results, area=area, mode=mode, service=service)


@app.route("/photographer/<int:photographer_id>")
def photographer_detail(photographer_id):
    photographer = get_photographer(photographer_id)
    if not photographer:
        flash("Photographer not found.", "error")
        return redirect(url_for("home"))
    return render_template("photographer.html", photographer=photographer)


@app.route("/book/<int:photographer_id>", methods=["GET", "POST"])
@login_required("customer")
def book(photographer_id):
    global next_booking_id
    photographer = get_photographer(photographer_id)
    if not photographer:
        flash("Photographer not found.", "error")
        return redirect(url_for("home"))
    if request.method == "POST":
        selected_date = request.form.get("date", "")
        selected_start = request.form.get("start", "")
        service = request.form.get("service", "")
        venue_type = request.form.get("venue_type", "")
        event_address = request.form.get("event_address", "").strip()
        event_notes = request.form.get("event_notes", "").strip()
        customer_name = request.form.get("customer_name", "").strip()
        customer_email = request.form.get("customer_email", "").strip()
        customer_phone = request.form.get("customer_phone", "").strip()
        slot = next((s for s in photographer["slots"] if s["date"] == selected_date and s["start"] == selected_start), None)

        if not all([selected_date, selected_start, service, venue_type, event_address, customer_name, customer_email, customer_phone]):
            flash("Please complete all required fields.", "error")
            return redirect(url_for("book", photographer_id=photographer_id))
        if not slot or not slot["available"]:
            flash("Sorry, that time slot is no longer available. Please choose another.", "error")
            return redirect(url_for("book", photographer_id=photographer_id))
        if service not in photographer["services"]:
            flash("Please select a valid service.", "error")
            return redirect(url_for("book", photographer_id=photographer_id))

        slot["available"] = False
        booking = {
            "id": next_booking_id, "photographer_id": photographer_id,
            "photographer_name": photographer["name"], "customer_name": customer_name,
            "customer_email": customer_email, "customer_phone": customer_phone,
            "date": selected_date, "start": slot["start"], "end": slot["end"],
            "service": service, "price": photographer["services"][service],
            "venue_type": venue_type, "event_address": event_address,
            "event_notes": event_notes, "status": "Confirmed",
            "created_at": datetime.now().isoformat(timespec="seconds")
        }
        bookings.append(booking)
        next_booking_id += 1
        return render_template("confirmation.html", booking=booking)

    available_slots = [s for s in photographer["slots"] if s["available"]]
    return render_template("book.html", photographer=photographer, slots=available_slots)


@app.route("/photographer-dashboard/<int:photographer_id>")
@login_required("photographer")
def photographer_dashboard(photographer_id):
    if session.get("photographer_id") != photographer_id:
        flash("You can only access your own photographer dashboard.", "error")
        return redirect(url_for("login_choice"))
    photographer = get_photographer(photographer_id)
    if not photographer:
        flash("Photographer not found.", "error")
        return redirect(url_for("login_choice"))
    own_bookings = [b for b in bookings if b["photographer_id"] == photographer_id]
    return render_template("photographer_dashboard.html", photographer=photographer, bookings=own_bookings)


@app.route("/photographer-dashboard/<int:photographer_id>/availability", methods=["POST"])
@login_required("photographer")
def add_availability(photographer_id):
    if session.get("photographer_id") != photographer_id:
        flash("You can only edit your own account.", "error")
        return redirect(url_for("login_choice"))
    photographer = get_photographer(photographer_id)
    if not photographer:
        flash("Photographer not found.", "error")
        return redirect(url_for("home"))
    slot_date, start, end = request.form.get("date", ""), request.form.get("start", ""), request.form.get("end", "")
    try:
        date.fromisoformat(slot_date)
        if not start < end:
            raise ValueError
    except ValueError:
        flash("Enter a valid date and a valid start/end time.", "error")
        return redirect(url_for("photographer_dashboard", photographer_id=photographer_id))
    duplicate = any(s["date"] == slot_date and s["start"] == start for s in photographer["slots"])
    if duplicate:
        flash("That time slot already exists.", "error")
    else:
        photographer["slots"].append({"date": slot_date, "start": start, "end": end, "available": True})
        flash("Availability added.", "success")
    return redirect(url_for("photographer_dashboard", photographer_id=photographer_id))


@app.route("/photographer-dashboard/<int:photographer_id>/prices", methods=["POST"])
@login_required("photographer")
def update_prices(photographer_id):
    if session.get("photographer_id") != photographer_id:
        flash("You can only edit your own account.", "error")
        return redirect(url_for("login_choice"))
    photographer = get_photographer(photographer_id)
    if not photographer:
        flash("Photographer not found.", "error")
        return redirect(url_for("home"))
    for service in photographer["services"]:
        raw_price = request.form.get(service)
        if raw_price:
            try:
                price = int(raw_price)
                if price < 0:
                    raise ValueError
                photographer["services"][service] = price
            except ValueError:
                flash(f"Enter a valid price for {service}.", "error")
                return redirect(url_for("photographer_dashboard", photographer_id=photographer_id))
    flash("Prices updated.", "success")
    return redirect(url_for("photographer_dashboard", photographer_id=photographer_id))


if __name__ == "__main__":
    app.run(debug=True)
