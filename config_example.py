# WordPress Auto-Poster Configuration
# Copy this file to config.py and fill in your actual credentials

WORDPRESS_CONFIG = {
    "site_url": "https://aiflow.to",
    "username": "your_wordpress_username",
    "application_password": "your_application_password",
    "default_category": 1,  # Usually 'Uncategorized'
    "default_author": 1,    # Usually admin user ID
    "affiliate_disclosure": "This post may contain affiliate links. We may earn a commission if you purchase through our links."
}

# Scheduling preferences
SCHEDULE_CONFIG = {
    "post_frequency": "daily",  # daily, weekly, monthly
    "preferred_hours": list(range(9, 22)),  # 9 AM to 9 PM
    "timezone": "UTC",
    "batch_size": 5  # Number of posts to create in batch
}

# SEO settings
SEO_CONFIG = {
    "default_keywords": ["AI", "technology", "automation"],
    "meta_description_length": 160,
    "include_structured_data": True,
    "auto_generate_excerpts": True
}

# Content settings
CONTENT_CONFIG = {
    "auto_format": True,
    "add_affiliate_disclosure": True,
    "auto_generate_tags": True,
    "max_tags_per_post": 10,
    "default_post_status": "draft"  # draft, publish, future
}