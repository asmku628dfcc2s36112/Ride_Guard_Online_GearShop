# Ride Guard Online GearShop Backend

This is the Django backend API for the Ride Guard Online GearShop frontend.

## Setup

1. Install Python dependencies in the workspace virtual environment:
   ```bash
   cd "Ride_Guard_Online_Gearshop_Backend"
   "..\.venv\Scripts\python.exe" -m pip install Django
   ```

2. Run Django migrations:
   ```bash
   "..\.venv\Scripts\python.exe" manage.py migrate
   ```

3. Start the backend server:
   ```bash
   "..\.venv\Scripts\python.exe" manage.py runserver 5000
   ```

4. API endpoints:
   - `GET /api/products/`
   - `GET /api/products/<id>/`
   - `POST /api/auth/signup/`
   - `POST /api/auth/login/`
   - `GET /api/cart/<userEmail>/`
   - `POST /api/cart/add/`
   - `POST /api/cart/update/`
   - `POST /api/cart/remove/`
