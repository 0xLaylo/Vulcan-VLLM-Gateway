"""
Health-aware routing
"""

from typing import List
from .router import Router
from server.health import HealthChecker

class HealthAwareRouter:
    def __init__(self, backends: List[str]):
        self.router = Router()
        self.health_checker = HealthChecker(backends)
        for backend in backends:
            self.router.add_backend(backend)

    async def route(self) -> str:
        """Route to healthy backend"""
        health_status = await self.health_checker.check_all()
        healthy_backends = [url for url, healthy in health_status.items() if healthy]
        if healthy_backends:
            return healthy_backends[0]
        raise Exception("No healthy backends available")

