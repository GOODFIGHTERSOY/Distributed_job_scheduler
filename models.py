# backend/models.py

from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    DateTime,
    ForeignKey,
    Text,
)

from sqlalchemy.orm import relationship

from datetime import datetime

from database import Base


# ==========================================
# USERS
# ==========================================

class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    username = Column(String(100), unique=True, nullable=False)

    email = Column(String(150), unique=True, nullable=False)

    password = Column(String(255), nullable=False)

    is_active = Column(Boolean, default=True)

    created_at = Column(DateTime, default=datetime.utcnow)

    organizations = relationship("Organization", back_populates="owner")



# ==========================================
# ORGANIZATIONS
# ==========================================

class Organization(Base):

    __tablename__ = "organizations"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(150), nullable=False)

    description = Column(Text)

    owner_id = Column(Integer, ForeignKey("users.id"))

    created_at = Column(DateTime, default=datetime.utcnow)

    owner = relationship("User", back_populates="organizations")

    projects = relationship(
        "Project",
        back_populates="organization",
        cascade="all, delete"
    )



# ==========================================
# PROJECTS
# ==========================================

class Project(Base):

    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(150), nullable=False)

    description = Column(Text)

    organization_id = Column(
        Integer,
        ForeignKey("organizations.id")
    )

    created_at = Column(DateTime, default=datetime.utcnow)

    organization = relationship(
        "Organization",
        back_populates="projects"
    )

    queues = relationship(
        "Queue",
        back_populates="project",
        cascade="all, delete"
    )



# ==========================================
# RETRY POLICIES
# ==========================================

class RetryPolicy(Base):

    __tablename__ = "retry_policies"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100))

    strategy = Column(String(50))

    max_retries = Column(Integer, default=3)

    delay = Column(Integer, default=30)

    created_at = Column(DateTime, default=datetime.utcnow)

    queues = relationship(
        "Queue",
        back_populates="retry_policy"
    )



# ==========================================
# QUEUES
# ==========================================

class Queue(Base):

    __tablename__ = "queues"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    priority = Column(Integer, default=1)

    concurrency_limit = Column(Integer, default=2)

    is_paused = Column(Boolean, default=False)

    statistics = Column(Text)

    project_id = Column(
        Integer,
        ForeignKey("projects.id")
    )

    retry_policy_id = Column(
        Integer,
        ForeignKey("retry_policies.id")
    )

    created_at = Column(DateTime, default=datetime.utcnow)

    project = relationship(
        "Project",
        back_populates="queues"
    )

    retry_policy = relationship(
        "RetryPolicy",
        back_populates="queues"
    )

    jobs = relationship(
        "Job",
        back_populates="queue",
        cascade="all, delete-orphan"
    )
    
# ==========================================
# JOBS
# ==========================================

class Job(Base):

    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(150), nullable=False)

    payload = Column(Text)

    status = Column(String(50), default="Queued")

    priority = Column(Integer, default=1)

    retry_count = Column(Integer, default=0)

    max_retries = Column(Integer, default=3)

    scheduled_time = Column(DateTime, nullable=True)

    queue_id = Column(Integer, ForeignKey("queues.id"))

    worker_id = Column(Integer, ForeignKey("workers.id"), nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)

    completed_at = Column(DateTime, nullable=True)

    queue = relationship("Queue", back_populates="jobs")

    worker = relationship("Worker", back_populates="jobs")

    executions = relationship(
        "JobExecution",
        back_populates="job",
        cascade="all, delete"
    )

    logs = relationship(
        "JobLog",
        back_populates="job",
        cascade="all, delete"
    )



# ==========================================
# WORKERS
# ==========================================

class Worker(Base):

    __tablename__ = "workers"

    id = Column(Integer, primary_key=True, index=True)

    worker_name = Column(String(100), unique=True)

    status = Column(String(50), default="Idle")

    last_heartbeat = Column(DateTime)

    created_at = Column(DateTime, default=datetime.utcnow)

    jobs = relationship(
        "Job",
        back_populates="worker"
    )

    heartbeats = relationship(
        "WorkerHeartbeat",
        back_populates="worker",
        cascade="all, delete"
    )



# ==========================================
# WORKER HEARTBEATS
# ==========================================

class WorkerHeartbeat(Base):

    __tablename__ = "worker_heartbeats"

    id = Column(Integer, primary_key=True, index=True)

    worker_id = Column(Integer, ForeignKey("workers.id"))

    heartbeat_time = Column(
        DateTime,
        default=datetime.utcnow
    )

    status = Column(String(50))

    worker = relationship(
        "Worker",
        back_populates="heartbeats"
    )



# ==========================================
# JOB EXECUTIONS
# ==========================================

class JobExecution(Base):

    __tablename__ = "job_executions"

    id = Column(Integer, primary_key=True, index=True)

    job_id = Column(Integer, ForeignKey("jobs.id"))

    worker_id = Column(Integer, ForeignKey("workers.id"))

    status = Column(String)

    start_time = Column(DateTime, default=datetime.utcnow)

    end_time = Column(DateTime)

    log = Column(String)
    job=relationship("Job",back_populates="executions")


# ==========================================
# JOB LOGS
# ==========================================

class JobLog(Base):

    __tablename__ = "job_logs"

    id = Column(Integer, primary_key=True, index=True)

    job_id = Column(Integer, ForeignKey("jobs.id"))

    log_message = Column(Text)

    log_level = Column(String(20))

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    job = relationship(
        "Job",
        back_populates="logs"
    )



# ==========================================
# SCHEDULED JOBS
# ==========================================

class ScheduledJob(Base):

    __tablename__ = "scheduled_jobs"

    id = Column(Integer, primary_key=True, index=True)

    job_name = Column(String(150))

    cron_expression = Column(String(100))

    next_run = Column(DateTime)

    is_active = Column(Boolean, default=True)



# ==========================================
# DEAD LETTER QUEUE
# ==========================================

class DeadLetterQueue(Base):

    __tablename__ = "dead_letter_queue"

    id = Column(Integer, primary_key=True, index=True)

    job_name = Column(String(150))

    payload = Column(Text)

    failed_reason = Column(Text)

    retry_attempts = Column(Integer)

    failed_at = Column(
        DateTime,
        default=datetime.utcnow
    )