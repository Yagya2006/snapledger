from pydantic import BaseModel
from typing import List
class CategorySummary(BaseModel):
    category: str
    total: float
    count:int
    
    class Config:
        from_attributes = True