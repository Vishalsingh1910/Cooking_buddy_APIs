#!/usr/bin/env python3
"""Test database integration"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from app.services.post_service import PostService

def test_database():
    """Test basic database operations"""
    print("Testing database operations...")
    
    try:
        with PostService() as service:
            # Create a test post
            print("Creating test post...")
            post_data = service.create_post(
                title="Test Recipe Post",
                content="This is a test post about a delicious recipe!"
            )
            print(f"Created post with ID: {post_data['id']}")
            
            # Add a like
            print("Adding like...")
            like_count = service.like_post(post_data['id'], "test_user")
            print(f"Post now has {like_count} likes")
            
            # Add a comment
            print("Adding comment...")
            comment_data = service.add_comment(
                post_data['id'], 
                "This looks delicious!", 
                "Food Lover"
            )
            print(f"Added comment: {comment_data['content']}")
            
            # Get all posts
            print("Fetching all posts...")
            posts = service.get_all_posts()
            print(f"Found {len(posts)} posts")
            
            for p in posts:
                print(f"- {p['title']} (Likes: {p['like_count']}, Comments: {p['comment_count']})")
        
        print("Database test completed successfully!")
        
    except Exception as e:
        print(f"Database test failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_database()