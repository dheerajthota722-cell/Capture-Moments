from datetime import datetime, date
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "replace-this-with-a-long-random-secret"

# STARTER VERSION:
# This version uses sample data so you can build and test the workflow locally.
# Login/registration is intentionally NOT included, as requested.
# Later, we will replace the sample data with DynamoDB and connect the login session.

photographers = [
    {
        "id": 1,
        "name": "Arjun Photography",
        "area": "Anantapur",
        "rating": 4.8,
        "reviews": 42,
        "experience": "5 years",
        "about": "Wedding, portrait and event photographer.",
        "photo": "https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=600",
        "portfolio": [
            "https://images.unsplash.com/photo-1519741497674-611481863552?w=900",
            "https://images.unsplash.com/photo-1511285560929-80b456fea0bc?w=900",
            "https://images.unsplash.com/photo-1511988617509-a57c8a288659?w=900"
        ],
        "services": {
            "Wedding": 25000,
            "Birthday": 5000,
            "Engagement": 10000,
            "Portrait": 2000
        },
        "slots": [
            {"date": "2027-01-10", "start": "09:00", "end": "12:00", "available": True},
            {"date": "2027-01-10", "start": "14:00", "end": "17:00", "available": True},
            {"date": "2027-01-11", "start": "10:00", "end": "13:00", "available": True}
        ]
    },
    {
        "id": 2,
        "name": "Moments Studio",
        "area": "Tadipatri",
        "rating": 4.6,
        "reviews": 28,
        "experience": "3 years",
        "about": "Creative event and family photography.",
        "photo": "https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=600",
        "portfolio": [
            "https://images.unsplash.com/photo-1492691527719-9d1e07e534b4?w=900",
            "https://images.unsplash.com/photo-1507504031003-b417219a0e4b?w=900"
        ],
        "services": {
            "Wedding": 22000,
            "Birthday": 4500,
            "Engagement": 9000,
            "Portrait": 1800
        },
        "slots": [
            {"date": "2027-01-10", "start": "09:00", "end": "11:00", "available": True},
            {"date": "2027-01-12", "start": "13:00", "end": "16:00", "available": True}
        ]
    }
]

bookings = []
next_booking_id = 1


def get_photographer(photographer_id):
    return next((p for p in photographers if p["id"] == photographer_id), None)


@app.route("/")
def home():
    # Nearby is the default. In this starter version, nearby matching uses
    # the city/area entered by the customer (GPS/radius search can be added later).
    mode = request.args.get("mode", "nearby").strip().lower()
    if mode not in ("nearby", "all"):
        mode = "nearby"

    area = request.args.get("area", "").strip()
    service = request.args.get("service", "").strip()

    if mode == "nearby":
        results = ([p for p in photographers if area.lower() in p["area"].lower()]
                   if area else [])
    else:
        results = photographers[:]

    if service:
        results = [p for p in results if service in p["services"]]

    # Show photographers with at least one available slot before others.
    results.sort(key=lambda p: not any(slot["available"] for slot in p["slots"]))

    return render_template("home.html", photographers=results, area=area,
                           mode=mode, service=service)


@app.route("/photographer/<int:photographer_id>")
def photographer_detail(photographer_id):
    photographer = get_photographer(photographer_id)
    if not photographer:
        flash("Photographer not found.", "error")
        return redirect(url_for("home"))
    return render_template("photographer.html", photographer=photographer)


@app.route("/book/<int:photographer_id>", methods=["GET", "POST"])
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

        slot = next((s for s in photographer["slots"]
                     if s["date"] == selected_date and s["start"] == selected_start), None)

        if not all([selected_date, selected_start, service, venue_type,
                    event_address, customer_name, customer_email, customer_phone]):
            flash("Please complete all required fields.", "error")
            return redirect(url_for("book", photographer_id=photographer_id))

        if not slot or not slot["available"]:
            flash("Sorry, that time slot is no longer available. Please choose another.", "error")
            return redirect(url_for("book", photographer_id=photographer_id))

        if service not in photographer["services"]:
            flash("Please select a valid service.", "error")
            return redirect(url_for("book", photographer_id=photographer_id))

        # Demo only: mark the slot unavailable in memory.
        # DynamoDB conditional writes will prevent double booking in the AWS version.
        slot["available"] = False
        booking = {
            "id": next_booking_id,
            "photographer_id": photographer_id,
            "photographer_name": photographer["name"],
            "customer_name": customer_name,
            "customer_email": customer_email,
            "customer_phone": customer_phone,
            "date": selected_date,
            "start": slot["start"],
            "end": slot["end"],
            "service": service,
            "price": photographer["services"][service],
            "venue_type": venue_type,
            "event_address": event_address,
            "event_notes": event_notes,
            "status": "Confirmed",
            "created_at": datetime.now().isoformat(timespec="seconds")
        }
        bookings.append(booking)
        next_booking_id += 1

        return render_template("confirmation.html", booking=booking)

    available_slots = [s for s in photographer["slots"] if s["available"]]
    return render_template("book.html", photographer=photographer, slots=available_slots)


@app.route("/photographer-dashboard/<int:photographer_id>")
def photographer_dashboard(photographer_id):
    photographer = get_photographer(photographer_id)
    if not photographer:
        flash("Photographer not found.", "error")
        return redirect(url_for("home"))
    own_bookings = [b for b in bookings if b["photographer_id"] == photographer_id]
    return render_template("photographer_dashboard.html",
                           photographer=photographer, bookings=own_bookings)


@app.route("/photographer-dashboard/<int:photographer_id>/availability", methods=["POST"])
def add_availability(photographer_id):
    photographer = get_photographer(photographer_id)
    if not photographer:
        flash("Photographer not found.", "error")
        return redirect(url_for("home"))

    slot_date = request.form.get("date", "")
    start = request.form.get("start", "")
    end = request.form.get("end", "")

    try:
        date.fromisoformat(slot_date)
        if not start < end:
            raise ValueError
    except ValueError:
        flash("Enter a valid date and a valid start/end time.", "error")
        return redirect(url_for("photographer_dashboard", photographer_id=photographer_id))

    duplicate = any(s["date"] == slot_date and s["start"] == start
                    for s in photographer["slots"])
    if duplicate:
        flash("That time slot already exists.", "error")
    else:
        photographer["slots"].append({
            "date": slot_date, "start": start, "end": end, "available": True
        })
        flash("Availability added.", "success")
    return redirect(url_for("photographer_dashboard", photographer_id=photographer_id))


@app.route("/photographer-dashboard/<int:photographer_id>/prices", methods=["POST"])
def update_prices(photographer_id):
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
