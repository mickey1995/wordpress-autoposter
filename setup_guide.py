#!/usr/bin/env python3
"""
WordPress Auto-Poster Setup and Usage Guide
"""

import sys
import os

def print_setup_guide():
    """Print comprehensive setup guide"""
    guide = """
========================================
WORDPRESS AUTO-POSTER SETUP GUIDE
========================================

1. WORDPRESS SETUP
-----------------
To use this auto-poster with your WordPress site (aiflow.to):

a) Enable REST API:
   - Go to WordPress Admin → Settings → Reading
   - Make sure "Allow REST API" is checked
   - The API at https://aiflow.to/wp-json should be accessible

b) Create Application Password:
   - Go to WordPress Admin → Users → Your Profile
   - Scroll down to "Application Passwords"
   - Enter an app name (e.g., "Auto-Poster")
   - Click "Add New Application Password"
   - Copy the generated password (format: xxxx xxxx xxxx xxxx xxxx xxxx)

c) Get User ID:
   - Your username is your WordPress admin username
   - User ID is usually 1 for admin, but you can check via API:
     https://aiflow.to/wp-json/wp/v2/users/me

2. CONFIGURATION
---------------
a) Copy the example config:
   cp config_example.py config.py

b) Edit config.py with your actual credentials:
   - username: Your WordPress username
   - application_password: The password generated in step 1b
   - default_category: Category ID (usually 1 for 'Uncategorized')
   - default_author: Your user ID

3. INSTALLATION
--------------
pip install -r requirements.txt

4. USAGE EXAMPLES
---------------

a) Test Connection:
   python -c "
from wordpress_autoposter import WordPressAutoPoster, WordPressConfig
from config import WORDPRESS_CONFIG
config = WordPressConfig(**WORDPRESS_CONFIG)
poster = WordPressAutoPoster(config)
poster.test_connection()
"

b) Create a Simple Post:
   python -c "
from wordpress_autoposter import WordPressAutoPoster, WordPressConfig
from config import WORDPRESS_CONFIG

config = WordPressConfig(**WORDPRESS_CONFIG)
poster = WordPressAutoPoster(config)

post_data = {
    'title': 'Test Auto-Post',
    'content': '<p>This is a test post created automatically.</p>',
    'categories': ['Technology'],
    'tags': ['test', 'automation'],
    'status': 'draft'
}

post_id = poster.create_post(**post_data)
print(f'Created post with ID: {post_id}')
"

c) Batch Create Posts:
   python -c "
from wordpress_autoposter import WordPressAutoPoster, WordPressConfig
from config import WORDPRESS_CONFIG

config = WordPressConfig(**WORDPRESS_CONFIG)
poster = WordPressAutoPoster(config)

posts = [
    {
        'title': 'AI Tool Review #1',
        'content': 'Content for first AI tool review...',
        'categories': ['AI Tools'],
        'tags': ['AI', 'review'],
        'status': 'draft'
    },
    {
        'title': 'AI Tool Review #2', 
        'content': 'Content for second AI tool review...',
        'categories': ['AI Tools'],
        'tags': ['AI', 'review'],
        'status': 'draft'
    }
]

created_ids = poster.batch_create_posts(posts)
print(f'Created {len(created_ids)} posts')
"

d) Upload Media and Use as Featured Image:
   python -c "
from wordpress_autoposter import WordPressAutoPoster, WordPressConfig
from config import WORDPRESS_CONFIG

config = WordPressConfig(**WORDPRESS_CONFIG)
poster = WordPressAutoPoster(config)

# Upload image
image_id = poster.upload_media('path/to/your/image.jpg', 'Featured Image Title')

# Create post with featured image
post_id = poster.create_post(
    title='Post with Image',
    content='<p>This post has a featured image.</p>',
    featured_image='path/to/your/image.jpg'  # Path or pass image_id directly
)
"

5. ADVANCED FEATURES
-------------------

a) Scheduled Posting:
   from datetime import datetime, timedelta
   
   # Schedule for tomorrow at 2 PM
   scheduled_time = datetime.now() + timedelta(days=1)
   scheduled_time = scheduled_time.replace(hour=14, minute=0, second=0, microsecond=0)
   
   post_id = poster.create_post(
       title='Scheduled Post',
       content='This post will be published automatically.',
       schedule_time=scheduled_time
   )

b) SEO Optimization:
   post_id = poster.create_post(
       title='SEO Optimized Post',
       content='Your content here...',
       keywords=['SEO', 'optimization', 'content'],
       meta_description='Best practices for SEO optimization in WordPress'
   )

c) Update Existing Post:
   success = poster.update_post(
       post_id=123,
       title='Updated Title',
       content='Updated content...',
       status='publish'
   )

6. ERROR HANDLING & LOGGING
--------------------------
All operations are logged to 'wordpress_autoposter.log'
Common issues and solutions:

a) 401 Unauthorized:
   - Check your username and application password
   - Ensure the password has correct permissions
   - Verify the password format (xxxx xxxx xxxx xxxx xxxx xxxx)

b) 403 Forbidden:
   - Check if REST API is enabled
   - Verify user has posting permissions
   - Check if any security plugins are blocking API access

c) Rate Limiting:
   - Built-in delays between batch posts
   - Implement retry logic for failed requests
   - Consider WordPress plugins that increase API limits

7. SECURITY NOTES
----------------
- Never commit your credentials to version control
- Use environment variables for sensitive data in production
- Limit application password permissions to only what's needed
- Regularly rotate application passwords
- Monitor your WordPress logs for API activity

8. PRODUCTION DEPLOYMENT
----------------------
For production use:

a) Use environment variables:
   export WP_SITE_URL="https://aiflow.to"
   export WP_USERNAME="your_username"
   export WP_APP_PASSWORD="your_password"
   
   Then modify config.py to use os.environ.get()

b) Add monitoring and alerting
c) Implement backup and recovery procedures
d) Set up proper logging rotation
e) Consider using a task queue for scheduled posts

9. TROUBLESHOOTING
-----------------
API Endpoints to check:
- Site info: https://aiflow.to/wp-json
- Posts: https://aiflow.to/wp-json/wp/v2/posts
- Categories: https://aiflow.to/wp-json/wp/v2/categories
- Tags: https://aiflow.to/wp-json/wp/v2/tags
- Users: https://aiflow.to/wp-json/wp/v2/users/me

Use curl to test endpoints:
curl -u "username:password" https://aiflow.to/wp-json/wp/v2/users/me

========================================
"""
    print(guide)

if __name__ == "__main__":
    print_setup_guide()