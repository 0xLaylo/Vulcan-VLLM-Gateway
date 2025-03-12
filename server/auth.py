"""
Authentication middleware
"""

from typing import Optional
import secrets

class AuthManager:
    def __init__(self):
        self.tokens: set[str] = set()

    def generate_token(self) -> str:
        """Generate API token"""
        token = secrets.token_urlsafe(32)
        self.tokens.add(token)
        return token

    def validate_token(self, token: str) -> bool:
        """Validate API token"""
        return token in self.tokens

