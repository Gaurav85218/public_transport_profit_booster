# 🚀 Quick Start Guide

Get the Public Transport Profit Booster running in 5 minutes!

## Prerequisites

- Python 3.9+
- Node.js 16+
- PostgreSQL running on localhost:5432
- Git

## Step 1: Clone & Setup Backend

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start backend server
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

✅ Backend running at: `http://localhost:8000`
📚 API Docs at: `http://localhost:8000/docs`

## Step 2: Setup Frontend (New Terminal)

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

✅ Frontend running at: `http://localhost:3000`

## Step 3: Access the Application

1. **Home Page:** `http://localhost:3000`
2. **Passenger Portal:** `http://localhost:3000/passenger`
3. **Provider Portal:** `http://localhost:3000/provider`

## Database Setup

The database tables are created automatically when the backend starts. Make sure PostgreSQL is running with:

```
Database: Automart
Username: postgres
Password: 12345
Port: 5432
```

## Sample API Calls

### Create a Vehicle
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

### Get All Vehicles
```bash
curl http://localhost:8000/vehicles
```

### Get Dashboard Summary
```bash
curl http://localhost:8000/analytics/summary
```

## Project Structure Overview

```
├── backend/
│   ├── app/
│   │   ├── models/      # Database models
│   │   ├── schemas/     # Data validation
│   │   ├── routes/      # API endpoints
│   │   ├── services/    # Business logic
│   │   └── main.py      # FastAPI app
│   └── requirements.txt
│
└── frontend/
    ├── src/
    │   ├── pages/       # Page components
    │   ├── services/    # API client
    │   ├── hooks/       # Custom hooks
    │   └── App.tsx      # Main component
    └── package.json
```

## Common Issues

### Backend won't start
- Check PostgreSQL is running
- Verify `.env` file has correct database URL
- Check port 8000 is not in use

### Frontend won't connect to backend
- Ensure backend is running on port 8000
- Check CORS is enabled in FastAPI
- Verify API base URL in `frontend/src/services/api.ts`

### Database connection error
- Verify PostgreSQL credentials in `.env`
- Create database: `createdb Automart`
- Check PostgreSQL is running: `psql -U postgres`

## Next Steps

1. **Add sample data** via API docs at `/docs`
2. **Explore dashboards** to see analytics
3. **Test booking flow** in passenger portal
4. **Review provider analytics** in provider portal

## Build for Production

### Backend
```bash
# No build needed, just deploy the Python app
```

### Frontend
```bash
cd frontend
npm run build
# Output in frontend/dist/
```

## Deployment

See [README.md](./README.md) for detailed deployment instructions to Render.

---

**Happy coding! 🎉**
