"""
Priority-based routing
"""

from typing import List, Tuple
from .router import Router

class PriorityRouter:
    def __init__(self, backends: List[Tuple[str, int]]):
        self.router = Router()
        self.priorities = {backend: priority for backend, priority in backends}
        for backend, _ in backends:
            self.router.add_backend(backend)

    def route(self) -> str:
        """Route to highest priority backend"""
        backends = sorted(self.router.backends, key=lambda b: self.priorities.get(b, 0), reverse=True)
        return backends[0] if backends else ""

