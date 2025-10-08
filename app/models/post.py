"""Post model and data structures"""
from pydantic import BaseModel
from typing import List, Dict

class Post(BaseModel):
    """Post data model"""
    id: int
    title: str
    content: str
    likes: int = 0
    comments: List[str] = []

class PostDatabase:
    """In-memory post database"""
    def __init__(self):
        self._posts: Dict[int, Post] = {}
    
    def create_post(self, post: Post) -> Post:
        """Create a new post"""
        if post.id in self._posts:
            raise ValueError("Post already exists!")
        self._posts[post.id] = post
        return post
    
    def get_post(self, post_id: int) -> Post:
        """Get a post by ID"""
        if post_id not in self._posts:
            raise ValueError("Post not found!")
        return self._posts[post_id]
    
    def get_all_posts(self) -> List[Post]:
        """Get all posts"""
        return list(self._posts.values())
    
    def like_post(self, post_id: int) -> int:
        """Like a post and return new like count"""
        post = self.get_post(post_id)
        post.likes += 1
        return post.likes
    
    def add_comment(self, post_id: int, comment: str) -> List[str]:
        """Add comment to post and return all comments"""
        post = self.get_post(post_id)
        post.comments.append(comment)
        return post.comments

# Global database instance
post_db = PostDatabase()