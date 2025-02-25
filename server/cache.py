"""
Response caching
"""

from typing import Optional, Dict, Any
import hashlib
import json

class ResponseCache:
    def __init__(self, ttl: int = 3600):
        self.cache: Dict[str, tuple[Any, float]] = {}
        self.ttl = ttl

    def _make_key(self, request: Dict[str, Any]) -> str:
        """Generate cache key from request"""
        request_str = json.dumps(request, sort_keys=True)
        return hashlib.md5(request_str.encode()).hexdigest()

    def get(self, request: Dict[str, Any]) -> Optional[Any]:
        """Get cached response"""
        key = self._make_key(request)
        if key in self.cache:
            response, timestamp = self.cache[key]
            import time
            if time.time() - timestamp < self.ttl:
                return response
            else:
                del self.cache[key]
        return None

    def set(self, request: Dict[str, Any], response: Any):
        """Cache response"""
        key = self._make_key(request)
        import time
        self.cache[key] = (response, time.time())

