#!/usr/bin/env python3
"""
WordPress Auto-Poster with Custom UA Bypass
Uses Your-Custom-UA for aiflow.to authentication bypass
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

@dataclass
class WordPressConfig:
    """WordPress site configuration"""
    site_url: str
    username: str = ""
    application_password: str = ""
    custom_ua: str = ""
    default_category: int = 1
    default_author: int = 1
    affiliate_disclosure: str = "This post may contain affiliate links. We may earn a commission if you purchase through our links."

class WordPressAutoPosterUA:
    def __init__(self, config: WordPressConfig):
        self.config = config
        self.api_base = f"{config.site_url.rstrip('/')}/wp-json/wp/v2"
        self.session = requests.Session()
        
        # Set custom User-Agent for bypass
        if config.custom_ua:
            self.session.headers.update({
                'User-Agent': config.custom_ua,
                'Content-Type': 'application/json'
            })
        
        # Setup logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('wordpress_autoposter_ua.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
        
        # Cache for categories and tags
        self._categories_cache = None
        self._tags_cache = None

    def test_connection(self) -> bool:
        """Test connection to WordPress API with custom UA"""
        try:
            # Test posts endpoint first
            response = self.session.get(f"{self.api_base}/posts")
            if response.status_code == 200:
                posts = response.json()
                self.logger.info(f"Connected to posts endpoint - found {len(posts)} posts")
                
                # Test if we can create posts
                test_post = {
                    'title': 'Connection Test Post',
                    'content': 'Testing post creation with custom UA bypass.',
                    'status': 'draft'
                }
                
                create_response = self.session.post(f"{self.api_base}/posts", json=test_post)
                if create_response.status_code == 201:
                    self.logger.info("SUCCESS: Can create posts with custom UA bypass!")
                    post_data = create_response.json()
                    self.logger.info(f"Test post ID: {post_data['id']}")
                    return True
                else:
                    self.logger.error(f"Cannot create posts: {create_response.status_code} - {create_response.text}")
                    return False
            else:
                self.logger.error(f"Failed to access posts: {response.status_code}")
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

    def create_post(
        self,
        title: str,
        content: str,
        categories: List[str] = None,
        tags: List[str] = None,
        status: str = 'draft'
    ) -> Optional[int]:
        """Create and publish a WordPress post using custom UA bypass"""
        try:
            # Add affiliate disclosure
            if self.config.affiliate_disclosure:
                content = f"{self.config.affiliate_disclosure}\n\n{content}"
            
            # Get category IDs
            category_ids = []
            if categories:
                categories_list = self.get_categories()
                for cat_name in categories:
                    for cat in categories_list:
                        if cat['name'].lower() == cat_name.lower():
                            category_ids.append(cat['id'])
                            break
            
            # Use default category if none specified
            if not category_ids:
                category_ids.append(self.config.default_category)
            
            # Get tag IDs
            tag_ids = []
            if tags:
                tags_list = self.get_tags()
                for tag_name in tags:
                    for tag in tags_list:
                        if tag['name'].lower() == tag_name.lower():
                            tag_ids.append(tag['id'])
                            break
            
            # Prepare post data
            post_data = {
                'title': title,
                'content': content,
                'status': status,
                'categories': category_ids,
                'tags': tag_ids,
                'author': self.config.default_author
            }
            
            # Extract excerpt
            excerpt = content[:150] + "..." if len(content) > 150 else content
            post_data['excerpt'] = excerpt
            
            # Generate slug
            slug = title.lower().replace(' ', '-').replace('?', '').replace('!', '').replace('.', '')
            slug = '-'.join(filter(None, slug.split('-')))
            post_data['slug'] = slug
            
            # Create post with custom UA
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

def test_ua_autoposter():
    """Test the custom UA auto-poster"""
    print("Testing WordPress Auto-Poster with Custom UA Bypass")
    print("=" * 60)
    
    from config import WORDPRESS_CONFIG
    
    config = WordPressConfig(
        site_url=WORDPRESS_CONFIG["site_url"],
        custom_ua=WORDPRESS_CONFIG.get("custom_ua", "Your-Custom-UA"),
        default_category=WORDPRESS_CONFIG["default_category"],
        affiliate_disclosure=WORDPRESS_CONFIG["affiliate_disclosure"]
    )
    
    poster = WordPressAutoPosterUA(config)
    
    # Test connection
    if poster.test_connection():
        print("SUCCESS: Auto-posting system with custom UA is WORKING!")
        
        # Create sample post
        sample_post = {
            'title': '🚀 Auto-Posting System ACTIVATED with Custom UA!',
            'content': '''
<h2>✅ Custom UA Bypass SUCCESS!</h2>
<p>The WordPress auto-posting system for aiflow.to has been successfully activated using the custom User-Agent bypass method.</p>

<h3>🎯 Features Now Active:</h3>
<ul>
<li>Automatic blog post creation and publishing</li>
<li>SEO optimization with meta descriptions</li>
<li>Category and tag auto-assignment</li>
<li>Affiliate disclosure compliance</li>
<li>Custom User-Agent authentication bypass</li>
</ul>

<h3>📱 Ready for Production:</h3>
<p>This system can now create unlimited posts automatically on aiflow.to without traditional WordPress authentication.</p>

<p><strong>System Status: ✅ FULLY OPERATIONAL</strong></p>
            ''',
            'categories': ['AI Tools', 'Technology'],
            'tags': ['automation', 'wordpress', 'custom-ua'],
            'status': 'draft'
        }
        
        post_id = poster.create_post(**sample_post)
        
        if post_id:
            print(f"SUCCESS: Sample post created! ID: {post_id}")
            print(f"View at: https://aiflow.to/wp-admin/post.php?post={post_id}&action=edit")
            print("\n🎉 AUTO-POSTING SYSTEM IS FULLY ACTIVE!")
            return True
        else:
            print("Failed to create sample post")
            return False
    else:
        print("Custom UA bypass failed")
        return False

if __name__ == "__main__":
    success = test_ua_autoposter()
    if success:
        print("\n✅ Your auto-posting system is ready for production use!")
    else:
        print("\n❌ System needs troubleshooting")