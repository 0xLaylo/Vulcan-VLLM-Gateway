"""
Health check utilities
"""

from typing import Dict
import httpx

class HealthChecker:
    def __init__(self, backend_urls: list[str]):
        self.backend_urls = backend_urls

    async def check_backend(self, url: str) -> bool:
        """Check if backend is healthy"""
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(f"{url}/health", timeout=5.0)
                return response.status_code == 200
        except:
            return False

    async def check_all(self) -> Dict[str, bool]:
        """Check all backends"""
        results = {}
        for url in self.backend_urls:
            results[url] = await self.check_backend(url)
        return results

