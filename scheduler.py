import time

from batch_predict import run_batch

print("Scheduler started. Press Ctrl+C to stop.")

while True:
    run_batch()
    time.sleep(300)  