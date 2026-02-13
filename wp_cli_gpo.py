#!/usr/bin/env python3
"""
WordPress Auto-Posting CLI for aiflow.to
Production-ready system with GPO bypass
"""

import sys
from production_autoposter import ProductionAutoPoster, WordPressConfig
from config import WORDPRESS_CONFIG

def create_post(title, content=None):
    """Create a new post"""
    config = WordPressConfig(
        site_url=WORDPRESS_CONFIG["site_url"],
        custom_ua=WORDPRESS_CONFIG.get("custom_ua", "Your-Custom-UA"),
        default_category=WORDPRESS_CONFIG["default_category"],
        affiliate_disclosure=WORDPRESS_CONFIG["affiliate_disclosure"],
        use_http_bypass=True
    )
    
    poster = ProductionAutoPoster(config)
    
    if content is None:
        content = f"<p>This is the post content for '{title}'.</p><p>Posted automatically via GPO bypass system.</p>"
    
    post_id = poster.create_post(
        title=title,
        content=content,
        categories=['AI Tools', 'Technology'],
        tags=['automation', 'aiflow'],
        status='draft'
    )
    
    if post_id:
        print(f"SUCCESS: Post created! ID: {post_id}")
        print(f"View at: {poster.admin_url}/post.php?post={post_id}&action=edit")
    else:
        print("Failed to create post")

def list_posts():
    """List existing posts"""
    config = WordPressConfig(
        site_url=WORDPRESS_CONFIG["site_url"],
        custom_ua=WORDPRESS_CONFIG.get("custom_ua", "Your-Custom-UA"),
        use_http_bypass=True
    )
    
    poster = ProductionAutoPoster(config)
    posts = poster.get_posts(limit=10)
    
    if posts:
        print(f"Found {len(posts)} recent posts:")
        for post in posts:
            print(f"  ID: {post.get('id')} - {post.get('title', {}).get('rendered', 'No title')}")
    else:
        print("No posts found")

def main():
    """CLI interface"""
    if len(sys.argv) < 2:
        print("WordPress Auto-Poster CLI for aiflow.to")
        print("Usage:")
        print("  python wp_cli_gpo.py create \"Post Title\"")
        print("  python wp_cli_gpo.py list")
        return
    
    command = sys.argv[1].lower()
    
    if command == "create":
        if len(sys.argv) < 3:
            print("Usage: python wp_cli_gpo.py create \"Post Title\"")
            return
        title = sys.argv[2]
        content = sys.argv[4] if len(sys.argv) > 4 and sys.argv[3] == "--content" else None
        create_post(title, content)
    
    elif command == "list":
        list_posts()
    
    else:
        print(f"Unknown command: {command}")
        print("Available commands: create, list")

if __name__ == "__main__":
    main()