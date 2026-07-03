
import schemas
from sqlalchemy.orm import Session

import models



def add_job(db, job):

    # Check if a similar job already exists
    existing_job = db.query(models.Job).filter(
        models.Job.name == job.name,
        models.Job.payload == job.payload,
        models.Job.status.in_(["PENDING", "RUNNING"])
    ).first()

    if existing_job:
        return {
            "message": "Job already exists",
            "job_id": existing_job.id
        }

    # Create a new job
    new_job = models.Job(
        name=job.name,
        queue_id=job.queue_id,
        payload=job.payload,
        status="PENDING",
        priority=1,
        retry_count=0,
        max_retries=3
    )

    db.add(new_job)
    db.commit()
    db.refresh(new_job)

    return new_job



def get_pending_jobs(db: Session):

    return db.query(models.Job).filter(

        models.Job.status == "PENDING"

    ).all()


def mark_running(job):
    job.status = "RUNNING"


def mark_completed(job):
    job.status = "COMPLETED"


def mark_failed(job):
    job.retry_count += 1

    if job.retry_count >= job.max_retries:
        job.status = "DEAD"
    else:
        job.status = "PENDING"
def add_job(db: Session, job: schemas.JobCreate):

    new_job = models.Job(
        name=job.name,
        queue_id=job.queue_id,
        payload=job.payload,
        status="PENDING",
        priority=1,
        retry_count=0,
        max_retries=3
    )

    db.add(new_job)
    db.commit()

    db.refresh(new_job)

    return new_job