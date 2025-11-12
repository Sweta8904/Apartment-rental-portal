# Residential Apartment Rental Portal - Starter Scaffold

This repository contains a minimal starter scaffold for the Residential Apartment Rental Portal:
- `frontend/` — Angular 20 skeleton (you must run `npm install` and `npm run build` or `ng serve`).
- `backend/` — Flask REST API (example endpoints for auth, bookings).
- `docker-compose.yml` — Compose file to run backend + PostgreSQL (and a placeholder for frontend).
- Demo credentials: admin@example.com / AdminPass123, user@example.com / UserPass123

## Quick start (local, development)

### Backend
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export FLASK_APP=app.py
export FLASK_ENV=development
flask run
```

### Frontend (Angular)
```bash
cd frontend
npm install
npm run start
```
(This scaffold assumes you have Node.js and Angular CLI installed.)

### Docker (example)
```bash
docker-compose up --build
```

## Notes
- This is a starter scaffold. You will need to run migrations and create the database.
- The Angular project is intentionally minimal; extend components, services and routing as needed.
