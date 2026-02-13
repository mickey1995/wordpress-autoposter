#!/usr/bin/env python3
"""
Quick Setup for aiflow.to WordPress Auto-Posting
Just run this script and follow the prompts to activate auto-posting
"""

import os
import sys
import json
from wordpress_autoposter import WordPressAutoPoster, WordPressConfig

def setup_wordpress_credentials():
    """Interactive setup for WordPress credentials"""
    print("aiflow.to WordPress Auto-Poster Setup")
    print("=" * 50)
    print()
    
    print("STEP 1: Get your WordPress Application Password")
    print("1. Go to: https://aiflow.to/wp-admin")
    print("2. Login with your admin credentials")
    print("3. Navigate to: Users > Your Profile > Application Passwords")
    print("4. Enter 'Auto-Poster' as app name")
    print("5. Click 'Add New Application Password'")
    print("6. Copy password (format: username password)")
    print()
    
    username = input("Enter your WordPress username: ").strip()
    app_password = input("Enter your application password: ").strip()
    
    if not username or not app_password:
        print("ERROR: Both username and password are required!")
        return None
    
    # Test connection
    config = WordPressConfig(
        site_url="https://aiflow.to",
        username=username,
        application_password=app_password
    )
    
    print("\nTesting connection to aiflow.to...")
    poster = WordPressAutoPoster(config)
    
    if poster.test_connection():
        print("Connection successful!")
        
        # Save credentials to config.py
        update_config_file(username, app_password)
        
        print("Configuration saved!")
        print()
        print("Auto-poster is now ready to use!")
        print()
        print("Next steps:")
        print("1. Test with: python wp_cli.py test")
        print("2. Create post: python wp_cli.py create 'Test Post'")
        print("3. Monitor logs: tail -f wordpress_autoposter.log")
        
        return config
    else:
        print("ERROR: Connection failed! Please check your credentials.")
        return None

def update_config_file(username, app_password):
    """Update config.py with actual credentials"""
    config_content = f"""# WordPress Auto-Poster Configuration
# Auto-generated setup for aiflow.to

WORDPRESS_CONFIG = {{
    "site_url": "https://aiflow.to",
    "username": "{username}",
    "application_password": "{app_password}",
    "default_category": 1,  # Usually 'Uncategorized'
    "default_author": 1,    # Usually admin user ID
    "affiliate_disclosure": "This post may contain affiliate links. We may earn a commission if you purchase through our links."
}}

# Scheduling preferences
SCHEDULE_CONFIG = {{
    "post_frequency": "daily",  # daily, weekly, monthly
    "preferred_hours": list(range(9, 22)),  # 9 AM to 9 PM
    "timezone": "UTC",
    "batch_size": 5  # Number of posts to create in batch
}}

# SEO settings
SEO_CONFIG = {{
    "default_keywords": ["AI", "technology", "automation"],
    "meta_description_length": 160,
    "include_structured_data": True,
    "auto_generate_excerpts": True
}}

# Content settings
CONTENT_CONFIG = {{
    "auto_format": True,
    "add_affiliate_disclosure": True,
    "auto_generate_tags": True,
    "max_tags_per_post": 10,
    "default_post_status": "draft"  # draft, publish, future
}}
"""
    
    with open('config.py', 'w') as f:
        f.write(config_content)

def create_sample_post():
    """Create a sample post to test the system"""
    print("\nCreating sample post...")
    
    from config import WORDPRESS_CONFIG
    
    config = WordPressConfig(**WORDPRESS_CONFIG)
    poster = WordPressAutoPoster(config)
    
    sample_post = {
        'title': "Test Post - Auto-Posting System Active",
        'content': '''
        <h2>🚀 Auto-Posting System is Live!</h2>
        <p>This is a test post to verify that the auto-posting system for aiflow.to is working correctly.</p>
        
        <h3>✅ Features Tested:</h3>
        <ul>
        <li>WordPress REST API connection</li>
        <li>Content formatting and SEO optimization</li>
        <li>Category and tag assignment</li>
        <li>Affiliate disclosure compliance</li>
        <li>Post scheduling and publishing</li>
        </ul>
        
        <h3>🎯 Next Steps:</h3>
        <p>Now you can:</p>
        <ul>
        <li>Create posts using: <code>python wp_cli.py create "Post Title"</code></li>
        <li>Upload media with: <code>python wp_cli.py upload image.jpg</code></li>
        <li>Batch create posts from JSON files</li>
        <li>Schedule posts for optimal times</li>
        </ul>
        
        <p><em>System Status: ✅ OPERATIONAL</em></p>
        ''',
        'categories': ['AI Tools', 'Technology'],
        'tags': ['testing', 'automation', 'wordpress'],
        'status': 'draft',
        'keywords': ['auto-posting', 'wordpress', 'testing'],
        'meta_description': 'Test post to verify aiflow.to auto-posting system is working correctly'
    }
    
    post_id = poster.create_post(**sample_post)
    
    if post_id:
        print(f"Sample post created successfully! Post ID: {post_id}")
        print(f"View at: https://aiflow.to/wp-admin/post.php?post={post_id}&action=edit")
        return True
    else:
        print("ERROR: Failed to create sample post")
        return False

def main():
    """Main setup process"""
    try:
        # Step 1: Setup credentials
        config = setup_wordpress_credentials()
        
        if not config:
            print("\nERROR: Setup failed. Please try again.")
            return False
        
        # Step 2: Create sample post
        if input("\nCreate a sample test post? (y/n): ").lower().startswith('y'):
            success = create_sample_post()
            
            if success:
                print("\nSUCCESS! SETUP COMPLETE!")
                print("Your auto-posting system is ready for aiflow.to")
                print("\nCommands:")
                print("  python wp_cli.py test                    # Test connection")
                print("  python wp_cli.py create 'Title'          # Create post")
                print("  python wp_cli.py list                    # List posts")
                print("  python wp_cli.py upload image.jpg        # Upload media")
                return True
            else:
                print("\nSetup complete but sample post failed")
                return False
        else:
            print("\nSetup complete! You can create posts anytime.")
            return True
            
    except Exception as e:
        print(f"\nSETUP ERROR: {str(e)}")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)