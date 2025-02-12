"""
Metrics collection
"""

from typing import Dict
import time

class MetricsCollector:
    def __init__(self):
        self.request_count = 0
        self.total_latency = 0.0
        self.error_count = 0

    def record_request(self, latency: float, success: bool = True):
        self.request_count += 1
        self.total_latency += latency
        if not success:
            self.error_count += 1

    def get_metrics(self) -> Dict[str, float]:
        avg_latency = self.total_latency / self.request_count if self.request_count > 0 else 0.0
        error_rate = self.error_count / self.request_count if self.request_count > 0 else 0.0
        return {
            "request_count": self.request_count,
            "avg_latency": avg_latency,
            "error_rate": error_rate
        }

