from .vehicles import router as vehicles_router
from .routes import router as routes_router
from .bookings import router as bookings_router
from .feedback import router as feedback_router
from .analytics import router as analytics_router

__all__ = [
    "vehicles_router",
    "routes_router",
    "bookings_router",
    "feedback_router",
    "analytics_router"
]
