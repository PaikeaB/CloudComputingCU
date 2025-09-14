from __future__ import annotations

from uuid import UUID, uuid4
from pydantic import BaseModel, Field

class Owner(BaseModel):
    id: UUID = Field(default_factory=uuid4, description="Owner ID")
    name: str = Field(
    ...,
    description = "Owner's full name",
    json_schema_extra={"example": "Jane Doe"}
    )

    model_config = {
        "json_schema_extra": {
            "example": {
                "id": "550e8400-e29b-41d4-a716-446655440000",
                "name": "Jane Doe"
            }
        }
    }