"""Post API routes"""
from flask import Blueprint, request, jsonify
from app.models.post import Post, post_db

post_bp = Blueprint('posts', __name__, url_prefix='/api/posts')

@post_bp.route('/', methods=['POST'])
def create_post():
    """Create a new post"""
    try:
        data = request.json
        if not data:
            return jsonify({"error": "No data provided"}), 400
        
        post = Post(**data)
        created_post = post_db.create_post(post)
        
        return jsonify({
            "message": "Post created successfully!",
            "post": created_post.dict()
        }), 201
        
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": f"Unexpected error: {str(e)}"}), 500

@post_bp.route('/', methods=['GET'])
def get_posts():
    """Get all posts"""
    try:
        posts = post_db.get_all_posts()
        return jsonify([post.dict() for post in posts])
    except Exception as e:
        return jsonify({"error": f"Unexpected error: {str(e)}"}), 500

@post_bp.route('/<int:post_id>/like', methods=['POST'])
def like_post(post_id: int):
    """Like a post"""
    try:
        likes = post_db.like_post(post_id)
        return jsonify({
            "message": "Post liked!",
            "likes": likes
        })
    except ValueError as e:
        return jsonify({"error": str(e)}), 404
    except Exception as e:
        return jsonify({"error": f"Unexpected error: {str(e)}"}), 500

@post_bp.route('/<int:post_id>/comment', methods=['POST'])
def comment_post(post_id: int):
    """Add comment to a post"""
    try:
        data = request.json
        if not data or 'comment' not in data:
            return jsonify({"error": "Comment text is required"}), 400
        
        comments = post_db.add_comment(post_id, data['comment'])
        return jsonify({
            "message": "Comment added!",
            "comments": comments
        })
    except ValueError as e:
        return jsonify({"error": str(e)}), 404
    except Exception as e:
        return jsonify({"error": f"Unexpected error: {str(e)}"}), 500