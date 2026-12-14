# SCAD Assignment 3 solutions

AI tool used throughout: OpenAI Codex (GPT-6), 14 December 2026. The prompts and outputs are in the separately submitted assignment PDF. The code repository is https://github.com/TropicalTalish/scad-assignment-3. Final Locust CSV files and console logs are in `evidence/`.

## Run

Install Python 3.11+ and `pip install -r requirements.txt`. In one terminal run `uvicorn booking_app:app --port 8000`; in another run `VARIANT=v1 locust -f booking_locustfile.py --host http://127.0.0.1:8000 --headless -u 100 -r 50 -t 30s --csv booking_v1_100`. Repeat with `VARIANT=v2` and 200 users, changing only variant or user count and restarting the server for each run. On PowerShell set the environment variable with `$env:VARIANT='v1'`.

For status tests run `uvicorn status_app:app --port 8001` and `locust -f status_locustfile.py --host http://127.0.0.1:8001 --headless -u 50 -r 50 -t 30s --csv status_poll_50`. Set `VARIANT` to `poll` or `sse`; repeat at 100 and 200 users, restarting the server for each run. The Locust CSV contains `GET` rows for HTTP response times and `OBS` rows for the elapsed time between a simulated status change and client observation.

These are teaching spikes, not production booking systems. The booking queue is in memory, has one worker, lacks persistence and result tracking, and accepts duplicate jobs. The status simulator advances all 50 orders together through a 15-second cycle and must be restarted for each comparable run.

