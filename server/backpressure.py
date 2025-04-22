"""
Backpressure handling
"""

from typing import Optional
from collections import deque

class BackpressureManager:
    def __init__(self, max_queue_size: int = 1000):
        self.max_queue_size = max_queue_size
        self.queue: deque = deque()

    def can_accept(self) -> bool:
        """Check if can accept new requests"""
        return len(self.queue) < self.max_queue_size

    def enqueue(self, request: dict) -> bool:
        """Enqueue request if possible"""
        if self.can_accept():
            self.queue.append(request)
            return True
        return False

