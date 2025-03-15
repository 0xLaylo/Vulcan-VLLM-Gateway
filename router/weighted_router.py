"""
Weighted routing
"""

from typing import List, Tuple
import random

class WeightedRouter:
    def __init__(self, backends: List[Tuple[str, float]]):
        self.backends = backends

    def route(self) -> str:
        """Route to backend based on weights"""
        total_weight = sum(weight for _, weight in self.backends)
        r = random.uniform(0, total_weight)
        cumulative = 0
        for backend, weight in self.backends:
            cumulative += weight
            if r <= cumulative:
                return backend
        return self.backends[0][0]

