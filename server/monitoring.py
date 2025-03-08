"""
Monitoring and observability
"""

from typing import Dict
import time
from prometheus_client import Counter, Histogram, Gauge

REQUEST_COUNT = Counter('vulcan_requests_total', 'Total requests')
REQUEST_LATENCY = Histogram('vulcan_request_latency_seconds', 'Request latency')
ACTIVE_CONNECTIONS = Gauge('vulcan_active_connections', 'Active connections')

class Monitor:
    @staticmethod
    def record_request(latency: float):
        """Record request metrics"""
        REQUEST_COUNT.inc()
        REQUEST_LATENCY.observe(latency)

    @staticmethod
    def set_connections(count: int):
        """Set active connections"""
        ACTIVE_CONNECTIONS.set(count)

