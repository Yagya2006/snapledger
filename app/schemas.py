

from pydantic import BaseModel
from typing import List
class CategorySummary(BaseModel):
    category: str
    total: float
    count:int
    
    class Config:
        from_attributes = True

class UserCreate(BaseModel):
    email: str
    password: str  
class Token(BaseModel):
    access_token: str
    token_type: str          