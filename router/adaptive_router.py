"""
Adaptive routing based on performance
"""

from typing import Dict
from .router import Router

class AdaptiveRouter:
    def __init__(self, backends: list[str]):
        self.router = Router()
        self.performance: Dict[str, float] = {}
        for backend in backends:
            self.router.add_backend(backend)
            self.performance[backend] = 1.0

    def update_performance(self, backend: str, latency: float):
        """Update backend performance metrics"""
        self.performance[backend] = latency

    def route(self) -> str:
        """Route to best performing backend"""
        best_backend = min(self.performance.items(), key=lambda x: x[1])[0]
        return best_backend

