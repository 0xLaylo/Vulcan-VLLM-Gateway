"""
Streaming response handler
"""

from typing import AsyncGenerator
import json

async def stream_response(chunks: AsyncGenerator[str, None]):
    """Stream response chunks"""
    async for chunk in chunks:
        yield f"data: {json.dumps(chunk)}\n\n"

