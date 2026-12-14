from locust import HttpUser, task, between
import os, uuid

VARIANT = os.getenv('VARIANT', 'v1')

class BookingUser(HttpUser):
    wait_time = between(2, 5)

    @task
    def book(self):
        self.client.post(f'/{VARIANT}/bookings', json={
            'student_id': str(uuid.uuid4()), 'seat_id': str(uuid.uuid4())
        }, name=f'/{VARIANT}/bookings')

