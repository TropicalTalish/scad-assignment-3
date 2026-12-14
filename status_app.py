from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import asyncio, time

app = FastAPI()
started = time.monotonic()
names = ('received', 'cooking', 'ready')

def state(order_id):
    if not 0 <= order_id < 50:
        return None
    return names[min(int((time.monotonic() - started) // 5), 2)]

@app.get('/status')
def status(order_id: int):
    return {'order_id': order_id, 'status': state(order_id)}

@app.get('/stream')
async def stream(order_id: int):
    async def events():
        previous = None
        while True:
            current = state(order_id)
            if current != previous:
                yield f'event: status\ndata: {current}\n\n'
                previous = current
            await asyncio.sleep(0.1)
    return StreamingResponse(events(), media_type='text/event-stream')

