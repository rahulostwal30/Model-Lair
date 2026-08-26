import random
import sys
import time
from datetime import datetime
from locust import HttpUser, task, events
from locust.exception import StopUser

real_stdout = sys.stdout
start_time = None
target = 0
count = 0


class Silencer:
    def write(self, *args, **kwargs):
        pass

    def flush(self):
        pass


@events.init.add_listener
def init(environment, **kwargs):
    global target
    sys.stdout = Silencer()
    target = environment.parsed_options.num_users


@events.test_start.add_listener
def start(environment, **kwargs):
    global start_time, count
    start_time = time.time()
    count = 0


@events.quitting.add_listener
def summary(environment, **kwargs):
    sys.stdout = real_stdout

    s = environment.stats.total
    success = s.num_requests - s.num_failures

    print("\n========================================")
    print("TEST SUMMARY")
    print("========================================")
    print(f"Datetime        : {datetime.now():%Y-%m-%d %H:%M:%S}")
    print(f"Successful reqs : {success}")
    print(f"Failed reqs     : {s.num_failures}")
    print(f"Execution time  : {time.time() - start_time:.2f}s")
    print("========================================")


class ChampionChallengerUser(HttpUser):

    @task
    def predict(self):
        global count

        payload = {
            "Age": random.randint(18, 65),
            "EstimatedSalary": random.randint(15000, 150000)
        }

        self.client.post("/predict", json=payload)

        count += 1

        if count >= target:
            self.environment.runner.quit()

        raise StopUser