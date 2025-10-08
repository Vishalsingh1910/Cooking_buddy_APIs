"""Recipe model and data structures"""
from pydantic import BaseModel
from typing import List

class RecipeRequest(BaseModel):
    """Recipe generation request model"""
    ingredients: List[str]

class Recipe(BaseModel):
    """Recipe response model"""
    title: str
    ingredients: List[str]
    steps: List[str]