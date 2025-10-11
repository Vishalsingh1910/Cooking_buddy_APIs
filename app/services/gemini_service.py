"""Gemini AI service for recipe generation"""
import google.generativeai as genai
import json
from typing import List, Dict, Any
from app.config import Config

class GeminiService:
    """Service for interacting with Gemini AI"""
    
    def __init__(self):
        self.api_key = Config.GEMINI_API_KEY
        self.model = None
        
        if self.api_key:
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel("gemini-1.5-flash")
    
    def generate_recipe(self, ingredients: List[str]) -> Dict[str, Any]:
        """Generate a recipe from ingredients using Gemini AI"""
        if not ingredients:
            raise ValueError("No ingredients provided")
        
        if not self.api_key or not self.model:
            # Return mock response for testing when API key is not set
            return {
                "title": f"Mock Recipe with {', '.join(ingredients[:3])}",
                "ingredients": ingredients + ["salt", "pepper", "oil"],
                "steps": [
                    "Prepare all ingredients",
                    f"Cook {ingredients[0]} until tender",
                    "Add remaining ingredients and season",
                    "Serve hot and enjoy!"
                ],
                "note": "This is a mock response. Set GEMINI_API_KEY environment variable for AI-generated recipes."
            }
        
        prompt = f"""
        Generate a recipe in JSON format using these ingredients: {ingredients}.
        Structure it like this:
        {{
          "title": "Recipe Title",
          "ingredients": ["item1", "item2"],
          "steps": ["step1", "step2"]
        }}
        """
        
        try:
            # Call Gemini
            gemini_response = self.model.generate_content(prompt)
            raw_text = gemini_response.text.strip()
            
            # Remove Markdown code fences if Gemini adds them
            if raw_text.startswith("```"):
                raw_text = raw_text.strip("`")
                if raw_text.startswith("json"):
                    raw_text = raw_text[4:].strip()
            
            # Try to parse JSON
            try:
                recipe_json = json.loads(raw_text)
                return recipe_json
            except json.JSONDecodeError:
                return {"raw": raw_text}
                
        except Exception as e:
            raise RuntimeError(f"Failed to generate recipe: {str(e)}")

# Global service instance
gemini_service = GeminiService()