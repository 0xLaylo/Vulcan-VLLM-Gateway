"""
Response compression
"""

import gzip
from typing import bytes

def compress_response(data: bytes) -> bytes:
    """Compress response data"""
    return gzip.compress(data)

def decompress_request(data: bytes) -> bytes:
    """Decompress request data"""
    return gzip.decompress(data)

