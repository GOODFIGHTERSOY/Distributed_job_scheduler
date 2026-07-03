from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

import models
from database import SessionLocal

router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/summary")
def summary(db: Session = Depends(get_db)):

    total_jobs = db.query(models.Job).count()

    completed = db.query(models.Job).filter(
        models.Job.status == "COMPLETED"
    ).count()

    failed = db.query(models.Job).filter(
        models.Job.status == "FAILED"
    ).count()

    dead = db.query(models.Job).filter(
        models.Job.status == "DEAD"
    ).count()

    pending = db.query(models.Job).filter(
        models.Job.status == "PENDING"
    ).count()

    running = db.query(models.Job).filter(
        models.Job.status == "RUNNING"
    ).count()

    return {
        "total_jobs": total_jobs,
        "completed_jobs": completed,
        "failed_jobs": failed,
        "dead_jobs": dead,
        "pending_jobs": pending,
        "running_jobs": running
    }