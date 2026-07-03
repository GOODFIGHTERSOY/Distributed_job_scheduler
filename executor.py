import random
import time


def execute_job(job):

    print(f"\nExecuting Job {job.id}")

    time.sleep(3)

    success = random.choice(
        [True, False]
    )

    if success:
        print("Job Completed")
        return True

    print("Job Failed")
    return False