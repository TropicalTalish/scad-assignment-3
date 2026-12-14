from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import asyncio, time

app = FastAPI()
started = time.monotonic()
names = ('received', 'cooking', 'ready')

def state(order_id):
    if not 0 <= order_id < 50:
        return None
    return names[int(((time.monotonic() - started) % 15) // 5)]

def changed_at():
    return started + int((time.monotonic() - started) // 5) * 5

@app.get('/status')
def status(order_id: int):
    return {'order_id': order_id, 'status': state(order_id), 'changed_at': changed_at()}

@app.get('/stream')
async def stream(order_id: int):
    async def events():
        previous = None
        while True:
            current = state(order_id)
            if current != previous:
                yield f'event: status\ndata: {current}|{changed_at()}\n\n'
                previous = current
            await asyncio.sleep(0.1)
    return StreamingResponse(events(), media_type='text/event-stream')

