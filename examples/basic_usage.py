"""
Basic usage example for Vulcan VLLM Gateway
"""

from clients.ts.src.client import VulcanClient, ChatMessage

async def main():
    client = VulcanClient("http://localhost:8000")
    
    messages: ChatMessage[] = [
        {"role": "user", "content": "Hello!"}
    ]
    
    response = await client.chat({
        "model": "llama-2-7b",
        "messages": messages,
        "temperature": 0.7
    })
    
    print(response)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())

