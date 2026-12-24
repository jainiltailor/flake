"""Order confirmation emails, sent from a background worker."""

import queue
import random
import threading
import time

outbox = []
_jobs = queue.Queue()


def _render(order_id):
    # Rendering the template takes a little while, more when the template cache is cold.
    time.sleep(0.08 if random.random() < 0.03 else random.uniform(0.002, 0.02))
    return f"Thanks for your order {order_id}!"


def _worker():
    while True:
        order_id = _jobs.get()
        outbox.append((order_id, _render(order_id)))
        _jobs.task_done()


threading.Thread(target=_worker, daemon=True).start()


def send_confirmation(order_id):
    """Queue the email and return straight away, so checkout stays fast."""
    _jobs.put(order_id)
