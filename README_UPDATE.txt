CAPTUREMOMENTS - LOGIN UPDATE

This package contains the complete updated Flask project.

FEATURES
- First page offers Customer Login and Photographer Login.
- Customer can create an account, log in, browse photographers and book.
- Photographer login opens that photographer's own dashboard.
- Photographer dashboard routes are protected by session login and photographer ID checks.
- Customer passwords are stored as Werkzeug password hashes in SQLite.
- Existing photographer discovery, profile, booking, confirmation, price and availability features are retained.

RUN LOCALLY
1. Extract this folder.
2. Open a terminal inside the CaptureMoments folder.
3. Install dependencies: pip install -r requirements.txt
4. Run: python app.py
5. Open http://127.0.0.1:5000

PHOTOGRAPHER DEMO LOGINS
All sample photographer accounts use password: Capture@123

1. photographer1@capturemoments.demo
2. photographer2@capturemoments.demo
3. photographer3@capturemoments.demo
4. photographer4@capturemoments.demo
5. photographer5@capturemoments.demo
6. photographer6@capturemoments.demo

CUSTOMER
Use "Create a customer account" to register with your own email and password.

RENDER SETTINGS
- Root Directory: CaptureMoments (if the GitHub repository contains this folder as its top-level project folder).
  If you upload the contents of this folder directly to the repository root, leave Root Directory blank.
- Build Command: pip install -r requirements.txt
- Start Command: gunicorn app:app
- Add environment variable SECRET_KEY with a long random value.
- Optional: set DATABASE_PATH to a persistent disk path, for example /var/data/capturemoments.db, and attach a Render persistent disk mounted at /var/data.
  Without a persistent disk, SQLite data may be lost when the service filesystem is replaced.

IMPORTANT PROTOTYPE LIMITATIONS
- Photographer accounts and their sample profiles are demo accounts, not real registrations.
- Photographer demo password is shared for demonstration only. Do not use these credentials for a real public service.
- Customer accounts use SQLite; for reliable persistence on Render, configure a persistent disk as described above.
- Booking data, sample photographer availability and prices are currently held in application memory and reset when the app restarts.
- Before production, add real photographer registration, password management, database-backed bookings, CSRF protection, rate limiting and secure account recovery.
