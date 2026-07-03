from fastapi import APIRouter

from sqlalchemy.orm import Session

from fastapi import Depends

from database import SessionLocal

import schemas

from job_manager import add_job

router = APIRouter(

    prefix="/jobs",

    tags=["Jobs"]

)


def get_db():

    db = SessionLocal()

    try:

        yield db

    finally:

        db.close()


@router.post("/")
def create_job(
    job: schemas.JobCreate,
    db: Session = Depends(get_db)
):
    return add_job(db, job)

    