# 🚍 Public Transport Profit Booster

A production-ready full-stack web application for smart transport management with two dashboards: Passenger Portal and Provider/Operator Portal.

## 🎯 Overview

This system improves transport efficiency, booking experience, route planning, and operator profitability using analytics and real-time data.

## 🏗️ Architecture

### Tech Stack

**Frontend:**
- React 18 with TypeScript
- Vite (build tool)
- Tailwind CSS (styling)
- React Router DOM (routing)
- Axios (HTTP client)
- Recharts (data visualization)

**Backend:**
- FastAPI (Python web framework)
- SQLAlchemy (ORM)
- Pydantic (data validation)
- PostgreSQL (database)
- Uvicorn (ASGI server)

**Hosting:**
- Render (deployment platform)

## 📁 Project Structure

```
.
├── backend/
│   ├── app/
│   │   ├── models/          # Database models
│   │   ├── schemas/         # Pydantic schemas
│   │   ├── routes/          # API endpoints
│   │   ├── services/        # Business logic
│   │   ├── utils/           # Utility functions
│   │   ├── main.py          # FastAPI app
│   │   ├── database.py      # Database config
│   │   └── config.py        # App config
│   ├── requirements.txt     # Python dependencies
│   └── .env                 # Environment variables
│
└── frontend/
    ├── src/
    │   ├── components/      # Reusable components
    │   ├── pages/           # Page components
    │   ├── services/        # API services
    │   ├── hooks/           # Custom hooks
    │   ├── layouts/         # Layout components
    │   ├── utils/           # Utility functions
    │   ├── App.tsx          # Main app component
    │   ├── main.tsx         # Entry point
    │   └── index.css        # Global styles
    ├── public/              # Static assets
    ├── package.json         # Node dependencies
    ├── tsconfig.json        # TypeScript config
    ├── vite.config.ts       # Vite config
    └── tailwind.config.js   # Tailwind config
```

## 🚀 Getting Started

### Prerequisites

- Python 3.9+
- Node.js 16+
- PostgreSQL 12+
- npm or yarn

### Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure database:**
   - Update `.env` with your PostgreSQL credentials
   - Default: `postgresql://postgres:12345@localhost:5432/Automart`

5. **Run migrations (if any):**
   ```bash
   # Tables are created automatically on app startup
   ```

6. **Start backend server:**
   ```bash
   python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

   Backend will be available at: `http://localhost:8000`
   API docs: `http://localhost:8000/docs`

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start development server:**
   ```bash
   npm run dev
   ```

   Frontend will be available at: `http://localhost:3000`

## 📊 Database Schema

### Tables

- **vehicles** - Fleet management
- **routes** - Route information
- **stops** - Route stops
- **bookings** - Passenger bookings
- **feedback** - Customer feedback and ratings

## 🔌 API Endpoints

### Vehicles
- `GET /vehicles` - Get all vehicles
- `GET /vehicles/active` - Get active vehicles
- `GET /vehicles/{id}` - Get vehicle by ID
- `POST /vehicles` - Create vehicle
- `PUT /vehicles/{id}` - Update vehicle
- `DELETE /vehicles/{id}` - Delete vehicle

### Routes
- `GET /routes` - Get all routes
- `GET /routes/search?source=X&destination=Y` - Search routes
- `GET /routes/{id}` - Get route by ID
- `POST /routes` - Create route
- `PUT /routes/{id}` - Update route
- `DELETE /routes/{id}` - Delete route

### Bookings
- `GET /bookings` - Get all bookings
- `GET /bookings/{id}` - Get booking by ID
- `GET /bookings/passenger/{email}` - Get passenger bookings
- `POST /bookings` - Create booking
- `POST /bookings/{id}/cancel` - Cancel booking
- `GET /bookings/route/{route_id}/available-seats` - Get available seats

### Feedback
- `GET /feedback` - Get all feedback
- `GET /feedback/{id}` - Get feedback by ID
- `POST /feedback` - Create feedback
- `GET /feedback/rating/average` - Get average rating

### Analytics
- `GET /analytics/summary` - Dashboard summary
- `GET /analytics/revenue?days=30` - Revenue analytics
- `GET /analytics/popular-routes?limit=10` - Popular routes
- `GET /analytics/passenger-trends?days=30` - Passenger trends

## 🎨 Features

### Passenger Portal
- ✅ Search and book routes
- ✅ View seat availability
- ✅ Booking history
- ✅ Cancel bookings
- ✅ Submit feedback and ratings
- ✅ Real-time vehicle tracking (UI ready)
- ✅ ETA updates (UI ready)

### Provider Portal
- ✅ Fleet management dashboard
- ✅ Revenue analytics
- ✅ Popular routes analysis
- ✅ Passenger trends
- ✅ Booking management
- ✅ Customer feedback review
- ✅ Route optimization (UI ready)

## 🔐 Security Features

- CORS enabled for cross-origin requests
- Input validation with Pydantic
- Database connection pooling
- Error handling and logging
- Environment-based configuration

## 📈 Performance Optimizations

- Database connection pooling
- Query optimization with SQLAlchemy
- Pagination support for large datasets
- Responsive UI with Tailwind CSS
- Efficient state management in React

## 🚢 Deployment

### Deploy to Render

1. **Backend:**
   - Push code to GitHub
   - Create new Web Service on Render
   - Connect GitHub repository
   - Set environment variables
   - Deploy

2. **Frontend:**
   - Build: `npm run build`
   - Deploy to Render Static Site or Vercel

## 📝 Environment Variables

### Backend (.env)
```
DATABASE_URL=postgresql://user:password@host:port/dbname
SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## 🧪 Testing

Run tests (to be implemented):
```bash
# Backend
pytest

# Frontend
npm run test
```

## 📚 API Documentation

Interactive API documentation available at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## 🤝 Contributing

1. Create a feature branch
2. Make your changes
3. Submit a pull request

## 📄 License

MIT License - feel free to use this project

## 📞 Support

For issues and questions, please create an issue in the repository.

---

**Built with ❤️ for efficient public transport management**
