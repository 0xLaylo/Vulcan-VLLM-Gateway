"""
Intelligent request router
"""

from enum import Enum
from typing import List, Optional

class RouteStrategy(Enum):
    ROUND_ROBIN = "round-robin"
    LEAST_CONNECTIONS = "least-connections"
    RANDOM = "random"

class Router:
    def __init__(self, strategy: RouteStrategy = RouteStrategy.ROUND_ROBIN):
        self.strategy = strategy
        self.backends: List[str] = []
        self.current_index = 0

    def add_backend(self, url: str):
        self.backends.append(url)

    def route(self) -> Optional[str]:
        if not self.backends:
            return None
        
        if self.strategy == RouteStrategy.ROUND_ROBIN:
            backend = self.backends[self.current_index]
            self.current_index = (self.current_index + 1) % len(self.backends)
            return backend
        elif self.strategy == RouteStrategy.RANDOM:
            import random
            return random.choice(self.backends)
        else:
            return self.backends[0]

