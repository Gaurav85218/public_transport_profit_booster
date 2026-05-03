# 🚀 Getting Started with Public Transport Profit Booster

## Welcome! 👋

This guide will help you get the application running in minutes.

---

## 📋 Prerequisites

Before you start, make sure you have:

- **Python 3.9+** - [Download](https://www.python.org/downloads/)
- **Node.js 16+** - [Download](https://nodejs.org/)
- **PostgreSQL 12+** - [Download](https://www.postgresql.org/download/)
- **Git** - [Download](https://git-scm.com/)
- **A code editor** - VS Code recommended

### Verify Installation

```bash
python --version      # Should be 3.9+
node --version        # Should be 16+
npm --version         # Should be 8+
psql --version        # Should be 12+
```

---

## 🗄️ Step 1: Setup PostgreSQL Database

### Windows
1. Open pgAdmin (comes with PostgreSQL)
2. Create new database named `Automart`
3. Verify connection on localhost:5432

### macOS/Linux
```bash
# Create database
createdb Automart

# Verify
psql -l | grep Automart
```

### Connection Details
```
Host: localhost
Port: 5432
Database: Automart
Username: postgres
Password: 12345
```

---

## 🔧 Step 2: Setup Backend

### 2.1 Navigate to Backend
```bash
cd backend
```

### 2.2 Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 2.3 Install Dependencies
```bash
pip install -r requirements.txt
```

### 2.4 Verify .env File
Check `backend/.env` contains:
```
DATABASE_URL=postgresql://postgres:12345@localhost:5432/Automart
SECRET_KEY=your-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 2.5 Start Backend Server
```bash
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

✅ **Backend is running!**
- API: `http://localhost:8000`
- Docs: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

---

## 💻 Step 3: Setup Frontend

### 3.1 Open New Terminal & Navigate to Frontend
```bash
cd frontend
```

### 3.2 Install Dependencies
```bash
npm install
```

### 3.3 Start Development Server
```bash
npm run dev
```

✅ **Frontend is running!**
- App: `http://localhost:3000`

---

## 🎯 Step 4: Access the Application

Open your browser and visit:

### Home Page
```
http://localhost:3000
```
- Overview of features
- Links to portals

### Passenger Portal
```
http://localhost:3000/passenger
```
- Route search
- Booking management
- Statistics

### Provider Portal
```
http://localhost:3000/provider
```
- Fleet management
- Revenue analytics
- Popular routes

---

## 🧪 Step 5: Test the API

### Option A: Using Swagger UI (Recommended)
1. Go to `http://localhost:8000/docs`
2. Click on any endpoint
3. Click "Try it out"
4. Click "Execute"

### Option B: Using cURL

#### Create a Vehicle
```bash
curl -X POST http://localhost:8000/vehicles \
  -H "Content-Type: application/json" \
  -d '{
    "registration_number": "BUS001",
    "vehicle_type": "Bus",
    "capacity": 50,
    "driver_name": "John Doe"
  }'
```

#### Get All Vehicles
```bash
curl http://localhost:8000/vehicles
```

#### Get Dashboard Summary
```bash
curl http://localhost:8000/analytics/summary
```

### Option C: Using Postman
1. Download [Postman](https://www.postman.com/downloads/)
2. Import API from `http://localhost:8000/openapi.json`
3. Test endpoints

---

## 📊 Sample Data

### Create Sample Vehicle
```bash
curl -X POST http://localhost:8000/vehicles \
  -H "Content-Type: application/json" \
  -d '{
    "registration_number": "BUS001",
    "vehicle_type": "Bus",
    "capacity": 50,
    "driver_name": "John Doe"
  }'
```

### Create Sample Route
```bash
curl -X POST http://localhost:8000/routes \
  -H "Content-Type: application/json" \
  -d '{
    "route_number": "R001",
    "source": "Central Station",
    "destination": "Airport",
    "distance": 25.5,
    "estimated_duration": 45,
    "base_fare": 150.0,
    "vehicle_id": 1,
    "departure_time": "08:00:00",
    "arrival_time": "08:45:00",
    "stops": []
  }'
```

### Create Sample Booking
```bash
curl -X POST http://localhost:8000/bookings \
  -H "Content-Type: application/json" \
  -d '{
    "route_id": 1,
    "vehicle_id": 1,
    "passenger_name": "Jane Smith",
    "passenger_email": "jane@example.com",
    "passenger_phone": "9876543210",
    "seat_number": "1A",
    "travel_date": "2024-05-01T08:00:00"
  }'
```

---

## 🐛 Troubleshooting

### Backend Won't Start

**Error: "Connection refused"**
- Check PostgreSQL is running
- Verify database exists: `psql -l`
- Check .env file has correct credentials

**Error: "Port 8000 already in use"**
```bash
# Find process using port 8000
lsof -i :8000  # macOS/Linux
netstat -ano | findstr :8000  # Windows

# Kill process
kill -9 <PID>  # macOS/Linux
taskkill /PID <PID> /F  # Windows
```

### Frontend Won't Start

**Error: "Port 3000 already in use"**
```bash
# Use different port
npm run dev -- --port 3001
```

**Error: "Cannot find module"**
```bash
# Reinstall dependencies
rm -rf node_modules package-lock.json
npm install
```

### Database Connection Error

**Error: "FATAL: password authentication failed"**
- Check PostgreSQL password in .env
- Default: `postgres` / `12345`
- Reset password if needed

**Error: "database 'Automart' does not exist"**
```bash
# Create database
createdb Automart
```

---

## 📁 Project Structure

```
.
├── backend/                    # FastAPI backend
│   ├── app/
│   │   ├── models/            # Database models
│   │   ├── schemas/           # Data validation
│   │   ├── services/          # Business logic
│   │   ├── routes/            # API endpoints
│   │   ├── main.py            # FastAPI app
│   │   ├── config.py          # Configuration
│   │   └── database.py        # Database setup
│   ├── requirements.txt
│   └── .env
│
├── frontend/                   # React frontend
│   ├── src/
│   │   ├── pages/             # Page components
│   │   ├── services/          # API client
│   │   ├── hooks/             # Custom hooks
│   │   ├── layouts/           # Layouts
│   │   ├── App.tsx            # Main app
│   │   └── main.tsx           # Entry point
│   ├── package.json
│   └── vite.config.ts
│
└── Documentation/              # Guides & docs
    ├── README.md
    ├── QUICKSTART.md
    └── ...
```

---

## 🎓 Learning Resources

### Backend (FastAPI)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy ORM](https://www.sqlalchemy.org/)
- [Pydantic Validation](https://docs.pydantic.dev/)

### Frontend (React)
- [React Documentation](https://react.dev/)
- [TypeScript Handbook](https://www.typescriptlang.org/docs/)
- [Tailwind CSS](https://tailwindcss.com/docs)

### Database (PostgreSQL)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [SQL Tutorial](https://www.w3schools.com/sql/)

---

## 📚 API Documentation

### Interactive Docs
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

### API Endpoints

#### Vehicles
- `GET /vehicles` - List all vehicles
- `POST /vehicles` - Create vehicle
- `GET /vehicles/{id}` - Get vehicle
- `PUT /vehicles/{id}` - Update vehicle
- `DELETE /vehicles/{id}` - Delete vehicle

#### Routes
- `GET /routes` - List all routes
- `GET /routes/search?source=X&destination=Y` - Search routes
- `POST /routes` - Create route
- `GET /routes/{id}` - Get route
- `PUT /routes/{id}` - Update route
- `DELETE /routes/{id}` - Delete route

#### Bookings
- `GET /bookings` - List all bookings
- `POST /bookings` - Create booking
- `GET /bookings/{id}` - Get booking
- `POST /bookings/{id}/cancel` - Cancel booking
- `GET /bookings/route/{id}/available-seats` - Get available seats

#### Feedback
- `GET /feedback` - List all feedback
- `POST /feedback` - Create feedback
- `GET /feedback/rating/average` - Get average rating

#### Analytics
- `GET /analytics/summary` - Dashboard summary
- `GET /analytics/revenue` - Revenue analytics
- `GET /analytics/popular-routes` - Popular routes
- `GET /analytics/passenger-trends` - Passenger trends

---

## 🚀 Next Steps

1. **Explore the API**
   - Visit `http://localhost:8000/docs`
   - Try different endpoints
   - Create sample data

2. **Explore the Frontend**
   - Visit `http://localhost:3000`
   - Navigate between pages
   - Check responsive design

3. **Read Documentation**
   - See README.md for full guide
   - See QUICKSTART.md for quick reference
   - See PROJECT_OVERVIEW.md for architecture

4. **Start Development**
   - Follow DEVELOPMENT_CHECKLIST.md
   - Implement Phase 2 features
   - Test thoroughly

---

## 💡 Tips & Tricks

### Hot Reload
- Backend: Changes auto-reload with `--reload` flag
- Frontend: Changes auto-refresh in browser

### Debug Mode
```bash
# Backend with debug output
python -m uvicorn app.main:app --reload --log-level debug
```

### Database Inspection
```bash
# Connect to database
psql -U postgres -d Automart

# List tables
\dt

# Describe table
\d vehicles

# Exit
\q
```

### Clear Cache
```bash
# Frontend
rm -rf node_modules/.vite

# Backend
find . -type d -name __pycache__ -exec rm -r {} +
```

---

## 📞 Getting Help

### Common Issues
- See TROUBLESHOOTING section above
- Check README.md for detailed guide
- Review DEVELOPMENT_CHECKLIST.md

### Resources
- [FastAPI Help](https://fastapi.tiangolo.com/help/)
- [React Help](https://react.dev/community/support)
- [Stack Overflow](https://stackoverflow.com/)

---

## ✅ Verification Checklist

- [ ] PostgreSQL running
- [ ] Database `Automart` created
- [ ] Backend dependencies installed
- [ ] Backend server running on port 8000
- [ ] Frontend dependencies installed
- [ ] Frontend server running on port 3000
- [ ] Can access `http://localhost:3000`
- [ ] Can access `http://localhost:8000/docs`
- [ ] Can create sample data via API

---

## 🎉 You're All Set!

Congratulations! Your development environment is ready.

### What to Do Now
1. Explore the application
2. Test the API endpoints
3. Review the code structure
4. Start implementing Phase 2

### Questions?
- Check the documentation files
- Review the code comments
- Refer to the learning resources

---

**Happy Coding! 🚀**

*Last Updated: April 29, 2026*
