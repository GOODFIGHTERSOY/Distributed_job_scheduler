from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

import models
from database import SessionLocal

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/stats")
def dashboard_stats(db: Session = Depends(get_db)):

    total_jobs = db.query(models.Job).count()

    pending_jobs = db.query(models.Job).filter(
        models.Job.status == "PENDING"
    ).count()

    running_jobs = db.query(models.Job).filter(
        models.Job.status == "RUNNING"
    ).count()

    completed_jobs = db.query(models.Job).filter(
        models.Job.status == "COMPLETED"
    ).count()

    failed_jobs = db.query(models.Job).filter(
        models.Job.status == "FAILED"
    ).count()

    dead_jobs = db.query(models.Job).filter(
        models.Job.status == "DEAD"
    ).count()

    total_queues = db.query(models.Queue).count()

    total_workers = db.query(models.Worker).count()

    return {
        "total_jobs": total_jobs,
        "pending_jobs": pending_jobs,
        "running_jobs": running_jobs,
        "completed_jobs": completed_jobs,
        "failed_jobs": failed_jobs,
        "dead_jobs": dead_jobs,
        "total_queues": total_queues,
        "total_workers": total_workers
    }