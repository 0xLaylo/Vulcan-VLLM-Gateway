"""
Load balancer implementation
"""

from typing import List, Optional
from .router import Router, RouteStrategy

class LoadBalancer:
    def __init__(self, backends: List[str], strategy: RouteStrategy = RouteStrategy.ROUND_ROBIN):
        self.router = Router(strategy)
        for backend in backends:
            self.router.add_backend(backend)

    def get_backend(self) -> Optional[str]:
        return self.router.route()

    def add_backend(self, url: str):
        self.router.add_backend(url)

    def remove_backend(self, url: str):
        # Remove backend logic
        pass

