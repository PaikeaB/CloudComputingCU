from uuid import UUID, uuid4
from pydantic import BaseModel, Field

class Pet(BaseModel):
    name: str = Field(
    ...,
    description = "Pet name",
    json_schema_extra={"example": "Whiskers"})
    owner_id: UUID = Field(..., description = "Owner ID this pet belongs to")


    model_config = {
        "json_schema_extra": {
            "example": {
                "name": "Whiskers",
                "owner_id": "550e8400-e29b-41d4-a716-446655440000"
            }
        }
    }
