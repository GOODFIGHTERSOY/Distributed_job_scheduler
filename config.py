from datetime import timedelta

DATABASE_URL = "sqlite:///./scheduler.db"

SECRET_KEY = "distributed_scheduler_secret_key_2026"

ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = 60

ACCESS_TOKEN_EXPIRE = timedelta(
    minutes=ACCESS_TOKEN_EXPIRE_MINUTES
)