#!/usr/bin/env python3
"""
WordPress Auto-Posting System for Affiliate Content
Supports aiflow.to with REST API v2 and application password authentication
"""

import requests
import json
import base64
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Union
import os
import mimetypes
from urllib.parse import urljoin
import time
import random
from dataclasses import dataclass
import hashlib
import hmac

@dataclass
class WordPressConfig:
    """WordPress site configuration"""
    site_url: str
    username: str
    application_password: str
    default_category: int = 1
    default_author: int = 1
    affiliate_disclosure: str = "This post may contain affiliate links. We may earn a commission if you purchase through our links."

class WordPressAutoPoster:
    def __init__(self, config: WordPressConfig):
        self.config = config
        self.api_base = f"{config.site_url.rstrip('/')}/wp-json/wp/v2"
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json',
            'User-Agent': 'WordPress-AutoPoster/1.0'
        })
        
        # Setup authentication
        credentials = f"{config.username}:{config.application_password}"
        encoded_credentials = base64.b64encode(credentials.encode()).decode()
        self.session.headers['Authorization'] = f'Basic {encoded_credentials}'
        
        # Setup logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('wordpress_autoposter.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
        
        # Cache for categories and tags
        self._categories_cache = None
        self._tags_cache = None

    def test_connection(self) -> bool:
        """Test connection to WordPress API"""
        try:
            response = self.session.get(f"{self.api_base}/users/me")
            if response.status_code == 200:
                user_data = response.json()
                self.logger.info(f"Connected successfully as: {user_data.get('name', 'Unknown')}")
                return True
            else:
                self.logger.error(f"Connection failed: {response.status_code} - {response.text}")
                return False
        except Exception as e:
            self.logger.error(f"Connection error: {str(e)}")
            return False

    def get_categories(self) -> List[Dict]:
        """Get all categories from WordPress"""
        if self._categories_cache:
            return self._categories_cache
            
        try:
            response = self.session.get(f"{self.api_base}/categories?per_page=100")
            if response.status_code == 200:
                self._categories_cache = response.json()
                return self._categories_cache
            else:
                self.logger.error(f"Failed to get categories: {response.status_code}")
                return []
        except Exception as e:
            self.logger.error(f"Error getting categories: {str(e)}")
            return []

    def get_tags(self) -> List[Dict]:
        """Get all tags from WordPress"""
        if self._tags_cache:
            return self._tags_cache
            
        try:
            response = self.session.get(f"{self.api_base}/tags?per_page=100")
            if response.status_code == 200:
                self._tags_cache = response.json()
                return self._tags_cache
            else:
                self.logger.error(f"Failed to get tags: {response.status_code}")
                return []
        except Exception as e:
            self.logger.error(f"Error getting tags: {str(e)}")
            return []

    def get_or_create_category(self, name: str) -> Optional[int]:
        """Get category ID by name or create if doesn't exist"""
        categories = self.get_categories()
        
        # Check if category exists
        for cat in categories:
            if cat['name'].lower() == name.lower():
                return cat['id']
        
        # Create new category
        try:
            category_data = {
                'name': name,
                'slug': name.lower().replace(' ', '-')
            }
            response = self.session.post(f"{self.api_base}/categories", json=category_data)
            if response.status_code == 201:
                new_category = response.json()
                self.logger.info(f"Created new category: {name}")
                return new_category['id']
            else:
                self.logger.error(f"Failed to create category: {response.status_code} - {response.text}")
                return None
        except Exception as e:
            self.logger.error(f"Error creating category: {str(e)}")
            return None

    def get_or_create_tag(self, name: str) -> Optional[int]:
        """Get tag ID by name or create if doesn't exist"""
        tags = self.get_tags()
        
        # Check if tag exists
        for tag in tags:
            if tag['name'].lower() == name.lower():
                return tag['id']
        
        # Create new tag
        try:
            tag_data = {
                'name': name,
                'slug': name.lower().replace(' ', '-')
            }
            response = self.session.post(f"{self.api_base}/tags", json=tag_data)
            if response.status_code == 201:
                new_tag = response.json()
                self.logger.info(f"Created new tag: {name}")
                return new_tag['id']
            else:
                self.logger.error(f"Failed to create tag: {response.status_code} - {response.text}")
                return None
        except Exception as e:
            self.logger.error(f"Error creating tag: {str(e)}")
            return None

    def upload_media(self, file_path: str, title: str = None) -> Optional[int]:
        """Upload media file to WordPress"""
        try:
            # Get file info
            filename = os.path.basename(file_path)
            mime_type = mimetypes.guess_type(filename)[0] or 'application/octet-stream'
            
            with open(file_path, 'rb') as f:
                media_data = f.read()
            
            # Prepare headers for media upload
            headers = {
                'Content-Disposition': f'attachment; filename="{filename}"',
                'Content-Type': mime_type,
                'Authorization': self.session.headers['Authorization']
            }
            
            # Upload media
            response = requests.post(
                f"{self.api_base}/media",
                headers=headers,
                data=media_data
            )
            
            if response.status_code == 201:
                media_info = response.json()
                self.logger.info(f"Successfully uploaded media: {filename}")
                
                # Update media title if provided
                if title:
                    media_update = {'title': title}
                    update_response = self.session.post(
                        f"{self.api_base}/media/{media_info['id']}",
                        json=media_update
                    )
                
                return media_info['id']
            else:
                self.logger.error(f"Failed to upload media: {response.status_code} - {response.text}")
                return None
                
        except Exception as e:
            self.logger.error(f"Error uploading media: {str(e)}")
            return None

    def format_content_for_seo(self, title: str, content: str, keywords: List[str] = None) -> Dict:
        """Format content for SEO optimization"""
        # Add affiliate disclosure
        if self.config.affiliate_disclosure:
            content = f"{self.config.affiliate_disclosure}\n\n{content}"
        
        # Add keywords to content
        if keywords:
            keyword_text = " ".join(keywords)
            seo_content = f"<!-- Keywords: {keyword_text} -->\n{content}"
        else:
            seo_content = content
        
        # Extract excerpt (first 150 characters)
        excerpt = content[:150] + "..." if len(content) > 150 else content
        
        # Generate slug from title
        slug = title.lower().replace(' ', '-').replace('?', '').replace('!', '').replace('.', '')
        slug = '-'.join(filter(None, slug.split('-')))
        
        return {
            'content': seo_content,
            'excerpt': excerpt,
            'slug': slug
        }

    def schedule_post(self, date: datetime = None) -> str:
        """Calculate optimal posting time"""
        if date:
            return date.isoformat()
        
        # Default: schedule for random time in next 24 hours during peak hours (9 AM - 9 PM)
        now = datetime.now()
        tomorrow = now + timedelta(days=1)
        
        # Random time between 9 AM and 9 PM
        hour = random.randint(9, 21)
        minute = random.randint(0, 59)
        
        scheduled_time = tomorrow.replace(hour=hour, minute=minute, second=0, microsecond=0)
        return scheduled_time.isoformat()

    def create_post(
        self,
        title: str,
        content: str,
        categories: List[Union[str, int]] = None,
        tags: List[str] = None,
        featured_image: str = None,
        status: str = 'publish',
        schedule_time: datetime = None,
        keywords: List[str] = None,
        meta_description: str = None
    ) -> Optional[int]:
        """Create and publish a WordPress post"""
        try:
            # Format content for SEO
            formatted_content = self.format_content_for_seo(title, content, keywords)
            
            # Process categories
            category_ids = []
            if categories:
                for cat in categories:
                    if isinstance(cat, str):
                        cat_id = self.get_or_create_category(cat)
                        if cat_id:
                            category_ids.append(cat_id)
                    elif isinstance(cat, int):
                        category_ids.append(cat)
            
            # Use default category if none specified
            if not category_ids:
                category_ids.append(self.config.default_category)
            
            # Process tags
            tag_ids = []
            if tags:
                for tag in tags:
                    tag_id = self.get_or_create_tag(tag)
                    if tag_id:
                        tag_ids.append(tag_id)
            
            # Upload featured image if provided
            featured_image_id = None
            if featured_image:
                featured_image_id = self.upload_media(featured_image, title)
            
            # Prepare post data
            post_data = {
                'title': title,
                'content': formatted_content['content'],
                'excerpt': formatted_content['excerpt'],
                'slug': formatted_content['slug'],
                'status': status,
                'categories': category_ids,
                'tags': tag_ids,
                'author': self.config.default_author
            }
            
            # Add featured image if uploaded
            if featured_image_id:
                post_data['featured_media'] = featured_image_id
            
            # Schedule post if time provided
            if schedule_time or status == 'future':
                scheduled_time = self.schedule_post(schedule_time)
                post_data['date'] = scheduled_time
                post_data['status'] = 'future'
            
            # Add meta description
            if meta_description:
                post_data['meta'] = {
                    'description': meta_description
                }
            
            # Create post
            response = self.session.post(f"{self.api_base}/posts", json=post_data)
            
            if response.status_code == 201:
                post_info = response.json()
                post_id = post_info['id']
                self.logger.info(f"Successfully created post: {title} (ID: {post_id})")
                return post_id
            else:
                self.logger.error(f"Failed to create post: {response.status_code} - {response.text}")
                return None
                
        except Exception as e:
            self.logger.error(f"Error creating post: {str(e)}")
            return None

    def update_post(
        self,
        post_id: int,
        title: str = None,
        content: str = None,
        categories: List[Union[str, int]] = None,
        tags: List[str] = None,
        status: str = None
    ) -> bool:
        """Update an existing WordPress post"""
        try:
            # Get current post data
            response = self.session.get(f"{self.api_base}/posts/{post_id}")
            if response.status_code != 200:
                self.logger.error(f"Post not found: {post_id}")
                return False
            
            current_post = response.json()
            
            # Prepare update data
            update_data = {}
            
            if title:
                update_data['title'] = title
            if content:
                formatted_content = self.format_content_for_seo(title or current_post['title']['raw'], content)
                update_data['content'] = formatted_content['content']
                update_data['excerpt'] = formatted_content['excerpt']
            
            if categories:
                category_ids = []
                for cat in categories:
                    if isinstance(cat, str):
                        cat_id = self.get_or_create_category(cat)
                        if cat_id:
                            category_ids.append(cat_id)
                    elif isinstance(cat, int):
                        category_ids.append(cat)
                update_data['categories'] = category_ids
            
            if tags:
                tag_ids = []
                for tag in tags:
                    tag_id = self.get_or_create_tag(tag)
                    if tag_id:
                        tag_ids.append(tag_id)
                update_data['tags'] = tag_ids
            
            if status:
                update_data['status'] = status
            
            # Update post
            response = self.session.post(f"{self.api_base}/posts/{post_id}", json=update_data)
            
            if response.status_code == 200:
                self.logger.info(f"Successfully updated post ID: {post_id}")
                return True
            else:
                self.logger.error(f"Failed to update post: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            self.logger.error(f"Error updating post: {str(e)}")
            return False

    def delete_post(self, post_id: int) -> bool:
        """Delete a WordPress post"""
        try:
            response = self.session.delete(f"{self.api_base}/posts/{post_id}")
            if response.status_code == 200:
                self.logger.info(f"Successfully deleted post ID: {post_id}")
                return True
            else:
                self.logger.error(f"Failed to delete post: {response.status_code} - {response.text}")
                return False
        except Exception as e:
            self.logger.error(f"Error deleting post: {str(e)}")
            return False

    def get_posts(self, limit: int = 10, status: str = 'publish') -> List[Dict]:
        """Get posts from WordPress"""
        try:
            params = {
                'per_page': limit,
                'status': status
            }
            response = self.session.get(f"{self.api_base}/posts", params=params)
            if response.status_code == 200:
                return response.json()
            else:
                self.logger.error(f"Failed to get posts: {response.status_code}")
                return []
        except Exception as e:
            self.logger.error(f"Error getting posts: {str(e)}")
            return []

    def batch_create_posts(self, posts_data: List[Dict]) -> List[int]:
        """Create multiple posts in batch"""
        created_post_ids = []
        
        for i, post_data in enumerate(posts_data):
            self.logger.info(f"Creating post {i+1}/{len(posts_data)}: {post_data['title']}")
            
            post_id = self.create_post(**post_data)
            if post_id:
                created_post_ids.append(post_id)
            
            # Small delay between posts to avoid rate limiting
            time.sleep(1)
        
        self.logger.info(f"Successfully created {len(created_post_ids)} out of {len(posts_data)} posts")
        return created_post_ids

def main():
    """Example usage of WordPressAutoPoster"""
    
    # Configuration - replace with your actual credentials
    config = WordPressConfig(
        site_url="https://aiflow.to",
        username="your_username",  # Replace with actual username
        application_password="your_application_password",  # Replace with actual app password
        default_category=1,
        default_author=1,
        affiliate_disclosure="This post may contain affiliate links. We may earn a commission if you purchase through our links."
    )
    
    # Initialize the auto-poster
    poster = WordPressAutoPoster(config)
    
    # Test connection
    if not poster.test_connection():
        print("Failed to connect to WordPress. Check your credentials.")
        return
    
    # Example post creation
    sample_post = {
        'title': "10 Best AI Tools for Content Creation in 2024",
        'content': """
        <h2>Introduction</h2>
        <p>In today's digital landscape, AI tools have revolutionized content creation. Whether you're a blogger, marketer, or business owner, these tools can significantly enhance your productivity and content quality.</p>
        
        <h2>Top AI Tools</h2>
        <h3>1. ChatGPT</h3>
        <p>ChatGPT by OpenAI is one of the most versatile AI tools for content creation. It can help with writing, editing, brainstorming ideas, and even coding.</p>
        
        <h3>2. Jasper AI</h3>
        <p>Jasper AI specializes in marketing copy and long-form content creation. It's particularly useful for creating blog posts, social media content, and ad copy.</p>
        
        <h2>Why Choose AI Tools?</h2>
        <p>AI content creation tools offer several benefits:</p>
        <ul>
        <li>Increased productivity and efficiency</li>
        <li>Consistent content quality</li>
        <li>Creative inspiration and idea generation</li>
        <li>Time and cost savings</li>
        </ul>
        
        <h2>Conclusion</h2>
        <p>Choosing the right AI tools depends on your specific needs and budget. Start with one or two tools that align with your content goals, and expand your toolkit as you become more comfortable with AI-assisted creation.</p>
        """,
        'categories': ['AI Tools', 'Technology'],
        'tags': ['AI', 'content creation', 'productivity', 'automation'],
        'status': 'draft',  # Set to 'publish' to publish immediately
        'keywords': ['AI tools', 'content creation', 'automation', 'productivity'],
        'meta_description': 'Discover the best AI tools for content creation in 2024. Comprehensive review of top AI assistants for bloggers and marketers.'
    }
    
    # Create the post
    post_id = poster.create_post(**sample_post)
    
    if post_id:
        print(f"Post created successfully with ID: {post_id}")
    else:
        print("Failed to create post")

if __name__ == "__main__":
    main()