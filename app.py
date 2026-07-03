from fastapi import FastAPI


from database import Base, engine

import models
import scheduler

from routes.auth_routes import router as auth_router
from routes.project_routes import router as project_router
from routes.queue_routes import router as queue_router
from routes.job_routes import router as job_router
from routes.dlq_routes import router as dlq_router
from routes.dashboard_routes import router as dashboard_router
from routes.worker_routes import router as worker_router
from routes.execution_routes import router as execution_router
from routes.analytics_routes import router as analytics_router
from routes.health_routes import router as health_router
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi import Request
from routes.ui_routes import router as ui_router

import os




app = FastAPI(
    title="Distributed Job Scheduler"
)

Base.metadata.create_all(bind=engine)

app.include_router(auth_router)
app.include_router(project_router)
app.include_router(queue_router)
app.include_router(job_router)
app.include_router(dlq_router)
app.include_router(dashboard_router)
app.include_router(worker_router)
app.include_router(execution_router)
app.include_router(analytics_router)
app.include_router(health_router)
templates = Jinja2Templates(directory="templates")
app.include_router(ui_router)

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

@app.get("/")
def home():

    return {
        "message": "API Running"
    }