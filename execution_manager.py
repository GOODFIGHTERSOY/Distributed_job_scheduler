from datetime import datetime

import models


def start_execution(db, job):

    execution = models.JobExecution(

        job_id=job.id,

        worker_id=job.worker_id,

        status="RUNNING",

        start_time=datetime.utcnow(),

        log="Execution Started"

    )

    db.add(execution)

    db.commit()

    db.refresh(execution)

    return execution


def finish_execution(db, execution, success):

    execution.end_time = datetime.utcnow()

    if success:

        execution.status = "COMPLETED"

        execution.log = "Job Completed Successfully"

    else:

        execution.status = "FAILED"

        execution.log = "Job Failed"

    db.commit()