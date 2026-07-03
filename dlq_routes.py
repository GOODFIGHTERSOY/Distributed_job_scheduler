from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

import models

from database import SessionLocal

router = APIRouter(
    prefix="/dead-letter",
    tags=["Dead Letter Queue"]
)


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


@router.get("/")
def dead_jobs(
    db: Session = Depends(get_db)
):

    return db.query(models.Job).filter(
        models.Job.status == "DEAD"
    ).all()