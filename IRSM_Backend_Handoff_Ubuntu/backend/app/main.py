from fastapi import FastAPI
from sqlalchemy import text

from app.database.connection import engine
from app.api.restaurant import router as restaurant_router
from app.api.table import router as table_router
from app.api.customer_event import router as customer_event_router
from app.api.prediction import router as prediction_router
from app.api.waiter import router as waiter_router
from app.api.occupancy_snapshot import router as occupancy_snapshot_router
from app.api.analytics import router as analytics_router
from app.api.video_job import router as video_job_router

app = FastAPI(
    title="Intelligent Restaurant Service Monitoring",
    description="Backend API for Restaurant Service Monitoring",
    version="1.0.0"
)

app.include_router(restaurant_router)
app.include_router(table_router)
app.include_router(customer_event_router)
app.include_router(prediction_router)
app.include_router(waiter_router)
app.include_router(occupancy_snapshot_router)
app.include_router(analytics_router)
app.include_router(video_job_router)

@app.get("/")
def home():
    return {
        "success": True,
        "message": "Intelligent Restaurant Monitoring Backend is running!"
    }


@app.get("/health")
def health_check():
    return {
        "success": True,
        "status": "healthy"
    }


@app.get("/health/database")
def database_health_check():
    try:
        with engine.connect() as connection:
            result = connection.execute(
                text("SELECT current_database(), current_user")
            )
            database, user = result.fetchone()

        return {
            "success": True,
            "database_status": "connected",
            "database": database,
            "user": user
        }

    except Exception:
        return {
            "success": False,
            "database_status": "disconnected"
        }
