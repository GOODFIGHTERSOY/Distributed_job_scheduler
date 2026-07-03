from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import schemas

from database import SessionLocal
from security import get_current_user

router = APIRouter(
    prefix="/queues",
    tags=["Queues"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def create_queue(
    queue: schemas.QueueCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    new_queue = models.Queue(
        name=queue.name,
        priority=queue.priority,
        max_concurrency=queue.max_concurrency,
        is_paused=False
    )

    db.add(new_queue)
    db.commit()
    db.refresh(new_queue)

    return new_queue


@router.get("/")
def get_queues(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return db.query(models.Queue).all()


@router.put("/{queue_id}/pause")
def pause_queue(
    queue_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    queue = db.query(models.Queue).filter(
        models.Queue.id == queue_id
    ).first()

    if queue is None:
        raise HTTPException(404, "Queue not found")

    queue.is_paused = True

    db.commit()

    return {
        "message": "Queue Paused"
    }


@router.put("/{queue_id}/resume")
def resume_queue(
    queue_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    queue = db.query(models.Queue).filter(
        models.Queue.id == queue_id
    ).first()

    if queue is None:
        raise HTTPException(404, "Queue not found")

    queue.is_paused = False

    db.commit()

    return {
        "message": "Queue Resumed"
    }


@router.get("/{queue_id}")
def queue_details(
    queue_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    queue = db.query(models.Queue).filter(
        models.Queue.id == queue_id
    ).first()

    if queue is None:
        raise HTTPException(404, "Queue not found")

    return queue