from database import SessionLocal

from job_manager import (
    get_pending_jobs,
    mark_running,
    mark_completed,
    mark_failed
)

from execution_manager import (
    start_execution,
    finish_execution
)

from executor import execute_job


def worker():

    db = SessionLocal()

    jobs = get_pending_jobs(db)

    for job in jobs:

        print(f"\nWorker picked Job {job.id}")

        # Mark job as running
        mark_running(job)
        db.commit()

        # Create execution record
        execution = start_execution(db, job)

        # Execute the job
        success = execute_job(job)

        # Update execution history
        finish_execution(
            db,
            execution,
            success
        )

        # Update job status
        if success:
            mark_completed(job)
        else:
            mark_failed(job)

        db.commit()

    db.close()

       