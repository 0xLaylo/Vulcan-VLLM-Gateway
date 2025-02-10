"""
Latency benchmark tests
"""

import time
import asyncio
from typing import List

async def benchmark_latency(requests: int = 100) -> List[float]:
    """Benchmark request latency"""
    latencies = []
    for _ in range(requests):
        start = time.time()
        # Simulate request
        await asyncio.sleep(0.01)
        latencies.append(time.time() - start)
    return latencies

if __name__ == "__main__":
    results = asyncio.run(benchmark_latency())
    print(f"Average latency: {sum(results) / len(results):.3f}s")

