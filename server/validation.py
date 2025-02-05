"""
Request validation utilities
"""

from typing import Dict, Any, Optional
from pydantic import BaseModel, ValidationError

class SchemaValidator:
    @staticmethod
    def validate_json_schema(schema: Dict[str, Any]) -> bool:
        """Validate JSON schema structure"""
        required_fields = ["type", "properties"]
        if schema.get("type") == "json_schema":
            if "json_schema" not in schema:
                return False
        return all(field in schema for field in required_fields)

    @staticmethod
    def validate_response_format(response_format: Optional[Dict[str, Any]]) -> bool:
        """Validate response_format parameter"""
        if not response_format:
            return True
        return SchemaValidator.validate_json_schema(response_format)

