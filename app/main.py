from fastapi import FastAPI
from app.routes import analytics
from app.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="TrackWise")

app.include_router(analytics.router)
