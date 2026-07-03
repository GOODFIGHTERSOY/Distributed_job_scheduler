from fastapi import Depends
from fastapi import HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from database import SessionLocal

import models

from jwt_handler import verify_access_token


oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/auth/login"
)


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


def get_current_user(

        token: str = Depends(oauth2_scheme),

        db: Session = Depends(get_db)

):

    payload = verify_access_token(token)

    if payload is None:

        raise HTTPException(

            status_code=401,

            detail="Invalid Token"

        )

    email = payload.get("sub")

    if email is None:

        raise HTTPException(

            status_code=401,

            detail="Token Invalid"

        )

    user = db.query(models.User).filter(

        models.User.email == email

    ).first()

    if user is None:

        raise HTTPException(

            status_code=401,

            detail="User Not Found"

        )

    return user