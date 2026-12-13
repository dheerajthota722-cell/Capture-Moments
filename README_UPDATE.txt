CAPTURE MOMENTS - UPDATE PACKAGE

Included replacement files:
- app.py
- templates/base.html
- templates/home.html
- templates/photographer.html
- static/css/style.css

How to apply:
1. Make a backup of your current GitHub repository.
2. Replace each file at the same path with the matching file in this package.
3. Keep your existing templates/book.html, templates/confirmation.html,
   templates/photographer_dashboard.html and requirements.txt unchanged.
4. Commit the changes to the main branch. Render should redeploy automatically.

What changed:
- New warm cream / plum visual theme and DM Sans + Playfair Display fonts.
- More attractive Nearby / Explore selection cards.
- Circular profile photos on listing cards and profile pages.
- City-level Google Maps search links.
- Six sample photographer profiles across six cities.
- Existing booking, confirmation and demo dashboard routes are retained.

Important demo notes:
- All added listings, names, ratings, reviews, prices, photos and slots are sample content.
- Nearby search is city/area text matching, not GPS or distance search.
- Map links search the listed city only; they do not identify a verified studio address.
- Data and bookings remain in memory and reset when the server restarts/redeploys.
- The Flask secret key is a placeholder; set a secure environment-based secret before production.
- Login and photographer registration remain intentionally unimplemented.
