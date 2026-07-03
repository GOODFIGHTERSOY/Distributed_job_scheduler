from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime

import models
from database import SessionLocal

router = APIRouter(
    prefix="/workers",
    tags=["Workers"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/{worker_id}/heartbeat")
def heartbeat(worker_id: int, db: Session = Depends(get_db)):

    worker = db.query(models.Worker).filter(
        models.Worker.id == worker_id
    ).first()

    if worker is None:
        raise HTTPException(status_code=404, detail="Worker not found")

    worker.last_heartbeat = datetime.utcnow()

    db.commit()

    return {
        "message": "Heartbeat Updated",
        "worker_id": worker.id,
        "last_heartbeat": worker.last_heartbeat
    }


@router.get("/")
def list_workers(db: Session = Depends(get_db)):
    return db.query(models.Worker).all()