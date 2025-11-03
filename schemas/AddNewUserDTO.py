from pydantic import BaseModel, EmailStr, Field
from datetime import datetime, timezone

class AddNewUserDTO(BaseModel):
    username: str
    email: EmailStr
    full_name: str
    hashed_password: str
    role_id: int
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
