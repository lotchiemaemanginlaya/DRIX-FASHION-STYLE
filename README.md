🏪 DRIX FASHION STYLE — Tailored & Resort Apparel Web App

DRIX FASHION STYLE is a web storefront and fitting appointment application built for tailored and resort apparel in Lapu-Lapu City. Customers can browse curated garments across categories, choose sizes (S, M, L, XL), filter or search pieces, manage items in a slide-over shopping bag, create member accounts, and schedule private or showroom fittings synced with Firebase Realtime Database.

👥 Co-Owners & Project Team
</br>Lotchie Mae Manginlaya — Co-Founder & Brand Direction
</br>Katesie Ann Montemayor — Co-Founder & Visual Styling
</br>Cristeof Noval — Co-Founder & Inventory / Reservations
</br>Ian Carl Enriquez — Co-Founder & Quality Assurance / Fittings

🛠️ Tech Stack & Multi-Module Architecture

HTML5 ( index.html ) — Single-page view switching ( Products , Appointments , 4 Owners ), slide-over shopping bag drawer, and member authentication modals.

CSS3 ( style.css ) — Responsive grid layouts, sticky header navigation, custom theme variables, and mobile-first breakpoints.

JavaScript ES6+ ( script.js ) — Category and search filtering, size selection (S, M, L, XL), localStorage bag persistence with fallback, member login/signup, and Firebase Realtime Database live sync.

Python 3 ( python -m http.server 8000 ) — Serves the project files locally over HTTP so ES module scripts () load without file:// restrictions.

🛍️ Showroom & Bag Hold Details
</br>Size Range: Garments support sizes S, M, L, and XL with size selection reflected directly on cards and inside the shopping bag.
</br>Showroom Location & Hours: Based in Lapu-Lapu City; fittings run Tuesday through Sunday from 11:00 AM to 6:00 PM.
</br>Bag Hold References: Requesting a bag hold records the items and subtotal to /bagHolds (with local fallback) and generates a reference code ( DF-XXXX ) for showroom pickup.

📁 Project Structure

drix-fashion-style/
</br>├── index.html      Main web interface, views & modals
</br>├── style.css       Responsive styling & UI layout
</br>├── script.js       Storefront logic, bag state & Firebase Realtime Database sync
</br>└── README.md       Project documentation
