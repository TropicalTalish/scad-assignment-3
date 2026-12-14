from locust import HttpUser, task, between
import os, random, time

VARIANT = os.getenv('VARIANT', 'poll')

class StatusUser(HttpUser):
    wait_time = between(1, 3)

    @task
    def view_status(self):
        order_id = random.randrange(50)
        if VARIANT == 'poll':
            for i in range(3):
                self.client.get('/status', params={'order_id': order_id}, name='/status')
                if i < 2:
                    time.sleep(2)
        else:
            with self.client.get('/stream', params={'order_id': order_id},
                                 name='/stream', stream=True, timeout=12,
                                 catch_response=True) as response:
                events = 0
                for line in response.iter_lines():
                    if line.startswith(b'data:'):
                        events += 1
                        if events == 2:
                            break

