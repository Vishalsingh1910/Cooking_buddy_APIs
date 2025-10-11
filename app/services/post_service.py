"""Post service for database operations"""
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import func
from typing import List, Optional, Dict, Any
from app.models.post import Post, Like, Comment
from app.database.db import SessionLocal

class PostService:
    """Service class for post operations"""
    
    def __init__(self):
        self.db: Session = SessionLocal()
    
    def __enter__(self):
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.db.close()
    
    def create_post(self, title: str, content: str) -> Dict[str, Any]:
        """Create a new post and return serialized data"""
        post = Post(title=title, content=content)
        self.db.add(post)
        self.db.commit()
        self.db.refresh(post)
        
        # Return serialized data immediately while session is active
        return {
            "id": post.id,
            "title": post.title,
            "content": post.content,
            "like_count": 0,  # New post has no likes
            "comment_count": 0,  # New post has no comments
            "created_at": post.created_at.isoformat() if post.created_at else None,
            "updated_at": post.updated_at.isoformat() if post.updated_at else None
        }
    
    def get_post(self, post_id: int) -> Optional[Dict[str, Any]]:
        """Get a post by ID with counts"""
        post = self.db.query(Post).filter(Post.id == post_id).first()
        if not post:
            return None
        
        # Get counts while session is active
        like_count = self.db.query(func.count(Like.id)).filter(Like.post_id == post_id).scalar() or 0
        comment_count = self.db.query(func.count(Comment.id)).filter(Comment.post_id == post_id).scalar() or 0
        
        return {
            "id": post.id,
            "title": post.title,
            "content": post.content,
            "like_count": like_count,
            "comment_count": comment_count,
            "created_at": post.created_at.isoformat() if post.created_at else None,
            "updated_at": post.updated_at.isoformat() if post.updated_at else None
        }
    
    def get_all_posts(self) -> List[Dict[str, Any]]:
        """Get all posts with counts ordered by creation date (newest first)"""
        posts = self.db.query(Post).order_by(Post.created_at.desc()).all()
        
        result = []
        for post in posts:
            # Get counts for each post while session is active
            like_count = self.db.query(func.count(Like.id)).filter(Like.post_id == post.id).scalar() or 0
            comment_count = self.db.query(func.count(Comment.id)).filter(Comment.post_id == post.id).scalar() or 0
            
            result.append({
                "id": post.id,
                "title": post.title,
                "content": post.content,
                "like_count": like_count,
                "comment_count": comment_count,
                "created_at": post.created_at.isoformat() if post.created_at else None,
                "updated_at": post.updated_at.isoformat() if post.updated_at else None
            })
        
        return result
    
    def like_post(self, post_id: int, user_identifier: str = None) -> int:
        """Add a like to a post and return new like count"""
        # Check if post exists
        post = self.db.query(Post).filter(Post.id == post_id).first()
        if not post:
            raise ValueError("Post not found")
        
        # Check if user already liked (if user_identifier provided)
        if user_identifier:
            existing_like = self.db.query(Like).filter(
                Like.post_id == post_id,
                Like.user_identifier == user_identifier
            ).first()
            if existing_like:
                raise ValueError("User already liked this post")
        
        like = Like(post_id=post_id, user_identifier=user_identifier)
        self.db.add(like)
        self.db.commit()
        
        # Return updated like count
        like_count = self.db.query(func.count(Like.id)).filter(Like.post_id == post_id).scalar() or 0
        return like_count
    
    def add_comment(self, post_id: int, content: str, author_name: str = None) -> Dict[str, Any]:
        """Add a comment to a post and return serialized comment"""
        # Check if post exists
        post = self.db.query(Post).filter(Post.id == post_id).first()
        if not post:
            raise ValueError("Post not found")
        
        comment = Comment(
            post_id=post_id,
            content=content,
            author_name=author_name
        )
        self.db.add(comment)
        self.db.commit()
        self.db.refresh(comment)
        
        # Return serialized comment data
        return {
            "id": comment.id,
            "content": comment.content,
            "author_name": comment.author_name,
            "created_at": comment.created_at.isoformat() if comment.created_at else None
        }
    
    def get_post_comments(self, post_id: int) -> List[Dict[str, Any]]:
        """Get all comments for a post"""
        comments = self.db.query(Comment).filter(
            Comment.post_id == post_id
        ).order_by(Comment.created_at.asc()).all()
        
        return [
            {
                "id": comment.id,
                "content": comment.content,
                "author_name": comment.author_name,
                "created_at": comment.created_at.isoformat() if comment.created_at else None
            }
            for comment in comments
        ]
    
    def delete_post(self, post_id: int) -> bool:
        """Delete a post and all associated likes/comments"""
        post = self.db.query(Post).filter(Post.id == post_id).first()
        if not post:
            return False
        
        self.db.delete(post)
        self.db.commit()
        return True