"""
Retry logic
"""

from typing import Callable, TypeVar, Optional
import asyncio

T = TypeVar('T')

async def retry(
    fn: Callable[[], T],
    max_attempts: int = 3,
    delay: float = 1.0
) -> Optional[T]:
    """Retry function with exponential backoff"""
    for attempt in range(max_attempts):
        try:
            return await fn()
        except Exception as e:
            if attempt == max_attempts - 1:
                raise
            await asyncio.sleep(delay * (2 ** attempt))
    return None

