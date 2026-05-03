from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine
from app.routes import (
    vehicles_router,
    routes_router,
    bookings_router,
    feedback_router,
    analytics_router
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="Public Transport Profit Booster API",
    description="Smart transport management system API",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(vehicles_router)
app.include_router(routes_router)
app.include_router(bookings_router)
app.include_router(feedback_router)
app.include_router(analytics_router)

@app.get("/")
def read_root():
    """Root endpoint"""
    return {
        "message": "Welcome to Public Transport Profit Booster API",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
