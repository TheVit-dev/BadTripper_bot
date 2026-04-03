# BadTripper

BadTripper is a pet project for motorcyclists in Bishkek. It combines a Telegram bot (aiogram) for registration and profile management with a web‑based 3D navigator (MapLibre GL JS). The backend is built on FastAPI, uses PostgreSQL (with SQLAlchemy), and provides REST API for user data and location storage. The map features geolocation, route building via OSRM, search for places (Nominatim), and a first‑person navigation mode (tilted 3D view). The project is fully containerized with Docker and serves as a portfolio example of a full‑cycle application: from bot development to backend, database, and frontend map integration.

**Tech stack:**  
- Python 3.11, FastAPI, SQLAlchemy, asyncpg, Pydantic  
- PostgreSQL  
- aiogram 3 (Telegram bot)  
- MapLibre GL JS, Leaflet, OSRM, Nominatim API  
- Git, GitHub Actions (planned)  

**Main features:**  
- User registration via Telegram bot  
- Real‑time geolocation with accuracy circle and heading  
- 3D navigator mode (pitch/bearing)  
- Route planning (A→B) with distance and time estimation  
- Address search (Nominatim)  
- User profile with name and motorcycle model (from DB)  
- Fully localisable, ready for self‑hosting