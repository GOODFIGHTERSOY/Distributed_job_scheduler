from apscheduler.schedulers.background import BackgroundScheduler

from worker import worker

scheduler = BackgroundScheduler()

scheduler.add_job(

    worker,

    "interval",

    seconds=10

)

scheduler.start()