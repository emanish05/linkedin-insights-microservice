from fastapi import FastAPI
from app.routes import router

app = FastAPI(title="LinkedIn Insights")

app.include_router(router, prefix="/api")
