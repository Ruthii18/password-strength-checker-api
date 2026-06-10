from pydantic import BaseModel

class PasswordInput(BaseModel):
    password: str
