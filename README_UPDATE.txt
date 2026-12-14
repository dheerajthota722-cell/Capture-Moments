CAPTUREMOMENTS - CUSTOMER + PHOTOGRAPHER ACCOUNT UPDATE

FEATURES
- Customer: separate login and registration, customer dashboard, photographer discovery and booking.
- Photographer: separate login and registration entry points.
- New photographer registration has two steps: (1) name, email and password; (2) bio, phone, location and specialization.
- Existing six demo photographer logins remain supported with their original shared demo password.
- Registered photographers can edit their name, bio, phone, location and specialization.
- Registered photographers can upload and delete portfolio images.
- Photographer service prices are saved in SQLite and restored on later dashboard visits, including for the original demo profiles.
- Existing photographer discovery, profile, booking, confirmation, price and availability routes are retained.
- Customer and photographer account details are stored in SQLite; passwords are hashed.

RUN LOCALLY
1. Extract the ZIP.
2. Open a terminal in the CaptureMoments folder.
3. Install: pip install -r requirements.txt
4. Run: python app.py
5. Visit: http://127.0.0.1:5000

EXISTING DEMO PHOTOGRAPHER ACCOUNTS
Password for all six original demo accounts: Capture@123
1. photographer1@capturemoments.demo
2. photographer2@capturemoments.demo
3. photographer3@capturemoments.demo
4. photographer4@capturemoments.demo
5. photographer5@capturemoments.demo
6. photographer6@capturemoments.demo

CUSTOMERS
Register from the Customer option using a unique email and a password of at least 8 characters.

NEW PHOTOGRAPHERS
Choose Photographer Register. Complete the account step, then complete the profile step. After registration, use the same email and password at Photographer Login.

RENDER SETTINGS
- Root Directory: CaptureMoments (if this folder is at the repository root); otherwise leave blank if its contents are at repository root.
- Build Command: pip install -r requirements.txt
- Start Command: gunicorn app:app
- Add SECRET_KEY with a long random value.
- Set DATABASE_PATH to a persistent disk path (for example /var/data/capturemoments.db) and mount a Render persistent disk at /var/data. Without persistent storage, account data may be lost on redeploy.
- Portfolio files are saved under static/uploads; for persistent production uploads, use persistent storage or object storage and configure the upload directory accordingly.

PROTOTYPE LIMITATIONS
- The six sample photographer listings and their demo password are demonstration data.
- Booking records remain in application memory and reset when the app restarts. Photographer prices and registered-photographer availability are stored in SQLite. The booking workflow itself has been retained; persistent booking storage is a separate future update.
- For a public production service, add CSRF protection, upload size limits and image validation, rate limiting, password recovery, and persistent database-backed bookings/availability/prices.
