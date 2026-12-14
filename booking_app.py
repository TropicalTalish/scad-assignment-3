from fastapi import FastAPI
from pydantic import BaseModel
from queue import Queue
from threading import Thread, Lock
import time

app = FastAPI()
jobs = Queue()
seats = set()
lock = Lock()

class Booking(BaseModel):
    student_id: str
    seat_id: str

def confirm(booking):
    time.sleep(0.3)
    with lock:
        if booking.seat_id in seats:
            return False
        seats.add(booking.seat_id)
        return True

def worker():
    while True:
        booking = jobs.get()
        try:
            confirm(booking)
        finally:
            jobs.task_done()

Thread(target=worker, daemon=True).start()

@app.post('/v1/bookings')
def book_v1(booking: Booking):
    return {'status': 'confirmed' if confirm(booking) else 'conflict'}

@app.post('/v2/bookings')
def book_v2(booking: Booking):
    jobs.put(booking)
    return {'status': 'received'}

