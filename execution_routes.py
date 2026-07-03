from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import SessionLocal

import models

router = APIRouter(

    prefix="/executions",

    tags=["Execution History"]

)


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


@router.get("/")
def execution_history(

    db: Session = Depends(get_db)

):

    return db.query(

        models.JobExecution

    ).all()


@router.get("/{job_id}")
def execution_by_job(

    job_id: int,

    db: Session = Depends(get_db)

):

    return db.query(

        models.JobExecution

    ).filter(

        models.JobExecution.job_id == job_id

    ).all()