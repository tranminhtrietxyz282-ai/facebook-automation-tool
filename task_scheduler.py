import schedule
import time

class TaskScheduler:
    def __init__(self):
        pass

    def schedule_task(self, task, interval):
        schedule.every(interval).seconds.do(task)

    def run(self):
        while True:
            schedule.run_pending()
            time.sleep(1)
