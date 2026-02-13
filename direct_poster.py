#!/usr/bin/env python3
"""
Direct WordPress Poster with Original Authentication
Uses the username and password you provided earlier
"""

import requests
import base64
from datetime import datetime
from config import WORDPRESS_CONFIG

def create_direct_post(title, content=None):
    """Create post using original WordPress authentication"""
    print(f"Creating post: {title}")
    
    # Use original credentials
    username = WORDPRESS_CONFIG["username"]
    password = WORDPRESS_CONFIG["application_password"]
    
    # Create basic authentication
    credentials = f"{username}:{password}"
    encoded_credentials = base64.b64encode(credentials.encode()).decode()
    
    headers = {
        'Authorization': f'Basic {encoded_credentials}',
        'Content-Type': 'application/json',
        'User-Agent': 'Your-Custom-UA'  # Keep the UA bypass
    }
    
    # Default content if not provided
    if content is None:
        content = f"<h2>{title}</h2><p>Post created using direct WordPress authentication method.</p><p>This ensures posts actually get published to aiflow.to.</p><p><em>Affiliate disclosure: This post contains affiliate links.</em></p>"
    
    # Prepare post data
    post_data = {
        'title': title,
        'content': content,
        'status': 'publish',  # Publish directly
        'categories': [1],  # Default category
        'tags': ['automation', 'wordpress', 'direct-auth']
    }
    
    try:
        # Create post via HTTPS
        response = requests.post(
            "https://aiflow.to/wp-json/wp/v2/posts",
            headers=headers,
            json=post_data,
            verify=True  # Use SSL for this method
        )
        
        print(f"Response Status: {response.status_code}")
        
        if response.status_code == 201:
            post_info = response.json()
            post_id = post_info['id']
            print(f"SUCCESS: Post created and published! ID: {post_id}")
            print(f"View at: https://aiflow.to/wp-admin/post.php?post={post_id}&action=edit")
            print(f"Public URL: https://aiflow.to?p={post_id}")
            return True
        else:
            print(f"Failed to create post: {response.status_code}")
            print(f"Response: {response.text[:500]}")
            return False
            
    except Exception as e:
        print(f"Error: {str(e)}")
        return False

def test_original_auth():
    """Test original authentication method"""
    print("Testing Original WordPress Authentication")
    print("=" * 50)
    
    username = WORDPRESS_CONFIG["username"]
    password = WORDPRESS_CONFIG["application_password"]
    
    print(f"Username: {username}")
    print(f"Password length: {len(password)} characters")
    
    # Test authentication
    credentials = f"{username}:{password}"
    encoded_credentials = base64.b64encode(credentials.encode()).decode()
    
    headers = {
        'Authorization': f'Basic {encoded_credentials}',
        'Content-Type': 'application/json',
        'User-Agent': 'Your-Custom-UA'
    }
    
    try:
        response = requests.get("https://aiflow.to/wp-json/wp/v2/users/me", headers=headers)
        print(f"Authentication Status: {response.status_code}")
        
        if response.status_code == 200:
            user_data = response.json()
            print(f"SUCCESS: Auth working as {user_data.get('name', 'Unknown')}")
            return True
        else:
            print(f"FAILED: {response.text[:200]}")
            return False
            
    except Exception as e:
        print(f"Error: {str(e)}")
        return False

def main():
    """Main function"""
    import sys
    
    if len(sys.argv) < 2:
        print("Direct WordPress Poster for aiflow.to")
        print("Usage:")
        print("  python direct_poster.py test")
        print("  python direct_poster.py create \"Post Title\"")
        return
    
    command = sys.argv[1].lower()
    
    if command == "test":
        test_original_auth()
    
    elif command == "create":
        if len(sys.argv) < 3:
            print("Usage: python direct_poster.py create \"Post Title\"")
            return
        
        title = sys.argv[2]
        content = sys.argv[4] if len(sys.argv) > 4 and sys.argv[3] == "--content" else None
        create_direct_post(title, content)
    
    else:
        print(f"Unknown command: {command}")

if __name__ == "__main__":
    main()