"""
Backend management
"""

from typing import List, Dict
from .health import HealthChecker

class BackendManager:
    def __init__(self, backends: List[str]):
        self.backends = backends
        self.health_checker = HealthChecker(backends)
        self.healthy_backends: List[str] = []

    async def update_health(self):
        """Update list of healthy backends"""
        health_status = await self.health_checker.check_all()
        self.healthy_backends = [
            url for url, healthy in health_status.items() if healthy
        ]

    def get_healthy_backends(self) -> List[str]:
        """Get list of healthy backends"""
        return self.healthy_backends.copy()

