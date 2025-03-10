"""
Streaming example
"""

import asyncio
import httpx

async def stream_chat():
    async with httpx.AsyncClient() as client:
        async with client.stream(
            'POST',
            'http://localhost:8000/v1/chat/completions',
            json={
                "model": "llama-2-7b",
                "messages": [{"role": "user", "content": "Hello"}],
                "stream": True
            }
        ) as response:
            async for line in response.aiter_lines():
                if line:
                    print(line)

if __name__ == "__main__":
    asyncio.run(stream_chat())

