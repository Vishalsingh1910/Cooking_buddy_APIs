"""Post API routes"""
from flask import Blueprint, request, jsonify
from app.services.post_service import PostService

post_bp = Blueprint('posts', __name__, url_prefix='/api/posts')

@post_bp.route('/', methods=['POST'])
def create_post():
    """Create a new post"""
    try:
        data = request.json
        if not data:
            return jsonify({"error": "No data provided"}), 400
        
        title = data.get('title')
        content = data.get('content')
        
        if not title or not content:
            return jsonify({"error": "Title and content are required"}), 400
        
        with PostService() as service:
            post_data = service.create_post(title=title, content=content)
            
        return jsonify({
            "message": "Post created successfully!",
            "post": post_data
        }), 201
        
    except Exception as e:
        return jsonify({"error": f"Unexpected error: {str(e)}"}), 500

@post_bp.route('/', methods=['GET'])
def get_posts():
    """Get all posts"""
    try:
        with PostService() as service:
            posts = service.get_all_posts()
            
        return jsonify(posts)
    except Exception as e:
        return jsonify({"error": f"Unexpected error: {str(e)}"}), 500

@post_bp.route('/<int:post_id>', methods=['GET'])
def get_post(post_id: int):
    """Get a specific post with its comments"""
    try:
        with PostService() as service:
            post_data = service.get_post(post_id)
            if not post_data:
                return jsonify({"error": "Post not found"}), 404
            
            comments = service.get_post_comments(post_id)
            
        post_data["comments"] = comments
        return jsonify(post_data)
    except Exception as e:
        return jsonify({"error": f"Unexpected error: {str(e)}"}), 500

@post_bp.route('/<int:post_id>/like', methods=['POST'])
def like_post(post_id: int):
    """Like a post"""
    try:
        data = request.json or {}
        user_identifier = data.get('user_identifier')
        
        with PostService() as service:
            like_count = service.like_post(post_id, user_identifier)
            
        return jsonify({
            "message": "Post liked!",
            "like_count": like_count
        })
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": f"Unexpected error: {str(e)}"}), 500

@post_bp.route('/<int:post_id>/comment', methods=['POST'])
def comment_post(post_id: int):
    """Add comment to a post"""
    try:
        data = request.json
        if not data or 'content' not in data:
            return jsonify({"error": "Comment content is required"}), 400
        
        content = data['content']
        author_name = data.get('author_name')
        
        with PostService() as service:
            comment_data = service.add_comment(post_id, content, author_name)
            
        return jsonify({
            "message": "Comment added!",
            "comment": comment_data
        })
    except ValueError as e:
        return jsonify({"error": str(e)}), 404
    except Exception as e:
        return jsonify({"error": f"Unexpected error: {str(e)}"}), 500

@post_bp.route('/<int:post_id>', methods=['DELETE'])
def delete_post(post_id: int):
    """Delete a post"""
    try:
        with PostService() as service:
            success = service.delete_post(post_id)
            
        if not success:
            return jsonify({"error": "Post not found"}), 404
            
        return jsonify({"message": "Post deleted successfully!"})
    except Exception as e:
        return jsonify({"error": f"Unexpected error: {str(e)}"}), 500