"""
Timeout handling
"""

import asyncio
from typing import TypeVar, Coroutine

T = TypeVar('T')

async def with_timeout(
    coro: Coroutine[None, None, T],
    timeout: float
) -> T:
    """Execute coroutine with timeout"""
    return await asyncio.wait_for(coro, timeout=timeout)

