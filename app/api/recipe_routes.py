"""Recipe API routes"""
from flask import Blueprint, request, jsonify
from app.services.gemini_service import gemini_service
from app.models.recipe import RecipeRequest

recipe_bp = Blueprint('recipe', __name__, url_prefix='/api/recipe')

@recipe_bp.route('/generate', methods=['POST'])
def generate_recipe():
    """Generate a recipe from ingredients"""
    try:
        data = request.json
        if not data:
            return jsonify({"error": "No data provided"}), 400
        
        # Validate request
        recipe_request = RecipeRequest(**data)
        
        # Generate recipe
        recipe = gemini_service.generate_recipe(recipe_request.ingredients)
        
        return jsonify(recipe)
        
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except RuntimeError as e:
        return jsonify({"error": str(e)}), 500
    except Exception as e:
        return jsonify({"error": f"Unexpected error: {str(e)}"}), 500