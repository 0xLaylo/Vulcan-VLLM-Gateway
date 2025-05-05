"""
Graceful shutdown handling
"""

import signal
import asyncio
from typing import List, Callable

class GracefulShutdown:
    def __init__(self):
        self.shutdown_handlers: List[Callable] = []
        self.shutting_down = False

    def register_handler(self, handler: Callable):
        """Register shutdown handler"""
        self.shutdown_handlers.append(handler)

    async def shutdown(self):
        """Execute shutdown handlers"""
        self.shutting_down = True
        for handler in self.shutdown_handlers:
            await handler()

