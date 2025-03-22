"""
Request queue
"""

from collections import deque
from typing import Optional
import asyncio

class RequestQueue:
    def __init__(self):
        self.queue: deque = deque()
        self.processing = False

    async def enqueue(self, request: dict):
        """Add request to queue"""
        self.queue.append(request)
        if not self.processing:
            await self.process()

    async def process(self):
        """Process queued requests"""
        self.processing = True
        while self.queue:
            request = self.queue.popleft()
            # Process request
            await asyncio.sleep(0.01)
        self.processing = False

