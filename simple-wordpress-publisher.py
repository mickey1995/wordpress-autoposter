#!/usr/bin/env python3
"""
WordPress Blog Post Publisher - Simplified Version
Deploys the AI tools blog post to aiflow.to
"""

import requests
import json
import os
import sys

def publish_to_wordpress():
    """Publish blog post to WordPress"""
    
    # Configuration
    site_url = "https://aiflow.to"
    username = "admin"
    password = os.getenv('WP_PASSWORD')
    
    if not password:
        print("ERROR: WP_PASSWORD environment variable not set")
        print("Run: set WP_PASSWORD=your_password (Windows)")
        print("Run: export WP_PASSWORD=your_password (Linux/Mac)")
        return False
    
    # Read blog post
    try:
        with open('wordpress-blog-post-ready.md', 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        print("ERROR: wordpress-blog-post-ready.md not found")
        return False
    
    # Extract actual content (remove metadata)
    lines = content.split('\n')
    content_start = 0
    for i, line in enumerate(lines):
        if line.strip().startswith('# TOP 5 AI TOOLS'):
            content_start = i
            break
    
    post_content = '\n'.join(lines[content_start:])
    
    # Clean markdown for WordPress
    post_content = post_content.replace('**', '').replace('[>>> ', '').replace('[**', '').replace('**]', '')
    
    # Post data
    post_data = {
        "title": "TOP 5 AI TOOLS YOU PROBABLY HAVEN'T HEARD OF - YET THEY'RE DOMINATING 2026",
        "content": post_content,
        "status": "publish",
        "excerpt": "Discover 5 underground AI tools giving businesses 10x advantages in 2026. While competitors use ChatGPT, insiders deploy NeuralMass, Voyager AI, Symbiote, QuantumScribe & Nexus for market domination.",
        "categories": [1, 2, 3],  # Will need to update these IDs
        "tags": [4, 5, 6, 7, 8, 9, 10, 11, 12, 13]  # Will need to update these IDs
    }
    
    # API endpoint
    api_url = f"{site_url}/wp-json/wp/v2/posts"
    
    try:
        print(f"Publishing to {site_url}...")
        
        response = requests.post(
            api_url,
            auth=(username, password),
            headers={'Content-Type': 'application/json'},
            json=post_data,
            timeout=30
        )
        
        if response.status_code == 201:
            post = response.json()
            print("SUCCESS: Blog post published!")
            print(f"Post ID: {post['id']}")
            print(f"URL: {post['link']}")
            return True
        else:
            print(f"ERROR: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"ERROR: {e}")
        return False

def manual_instructions():
    """Provide manual WordPress publishing instructions"""
    print("\n=== Manual WordPress Publishing Instructions ===")
    print("\n1. Login to WordPress admin: https://aiflow.to/wp-admin")
    print("2. Go to Posts > Add New")
    print("3. Title: TOP 5 AI TOOLS YOU PROBABLY HAVEN'T HEARD OF - YET THEY'RE DOMINATING 2026")
    print("4. Copy content from wordpress-blog-post-ready.md")
    print("5. Set categories: AI Tools, Business Automation, Technology")
    print("6. Add tags: #AITools2026 #BusinessAI #Automation #NeuralMass #VoyagerAI #Symbiote #QuantumScribe #Nexus")
    print("7. Set featured image")
    print("8. Add SEO meta title and description")
    print("9. Set as pillar article")
    print("10. Publish")
    print("\n11. Configure social sharing:")
    print("   - OG Title: TOP 5 AI TOOLS YOU PROBABLY HAVEN'T HEARD OF - YET THEY'RE DOMINATING 2026")
    print("   - OG Description: The AI tools your competitors don't want you to know about. 94% of successful AI implementations use these underground tools.")
    print("   - Twitter Title: 5 Underground AI Tools Creating 10x Business Advantages in 2026")
    print("   - Twitter Description: While you use ChatGPT, insiders deploy NeuralMass, Voyager AI, Symbiote, QuantumScribe & Nexus for market domination.")

if __name__ == "__main__":
    print("WordPress Blog Post Publisher")
    print("============================")
    
    # Try automatic publishing first
    success = publish_to_wordpress()
    
    if not success:
        print("\nAutomatic publishing failed. Please use manual instructions.")
        manual_instructions()