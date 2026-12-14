from locust import HttpUser, task, between
import os, random, time

VARIANT = os.getenv('VARIANT', 'poll')

class StatusUser(HttpUser):
    wait_time = between(1, 3)

    @task
    def view_status(self):
        order_id = random.randrange(50)
        if VARIANT == 'poll':
            previous = None
            for i in range(3):
                response = self.client.get('/status', params={'order_id': order_id}, name='/status')
                data = response.json()
                if previous is not None and data['status'] != previous:
                    self.environment.events.request.fire(request_type='OBS', name='/status-staleness',
                        response_time=(time.monotonic() - data['changed_at']) * 1000,
                        response_length=0, exception=None)
                previous = data['status']
                if i < 2:
                    time.sleep(2)
        else:
            with self.client.get('/stream', params={'order_id': order_id},
                                 name='/stream', stream=True, timeout=12,
                                 catch_response=True) as response:
                event_count = 0
                for line in response.iter_lines():
                    if line.startswith(b'data:'):
                        event_count += 1
                        if event_count == 2:
                            changed_at = float(line.split(b'|')[1])
                            self.environment.events.request.fire(request_type='OBS',
                                name='/stream-staleness',
                                response_time=(time.monotonic() - changed_at) * 1000,
                                response_length=0, exception=None)
                            break

