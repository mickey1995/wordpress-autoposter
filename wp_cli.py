#!/usr/bin/env python3
"""
WordPress Auto-Poster CLI Interface
Provides command-line interface for easy usage
"""

import argparse
import json
import sys
from datetime import datetime, timedelta
from pathlib import Path

try:
    from wordpress_autoposter import WordPressAutoPoster, WordPressConfig
    from config import WORDPRESS_CONFIG
except ImportError as e:
    print(f"Error importing required modules: {e}")
    print("Make sure config.py exists and is properly configured.")
    sys.exit(1)

def load_config():
    """Load WordPress configuration"""
    return WordPressConfig(**WORDPRESS_CONFIG)

def test_connection(args):
    """Test connection to WordPress"""
    config = load_config()
    poster = WordPressAutoPoster(config)
    
    if poster.test_connection():
        print("✅ Connection successful!")
        
        # Get basic site info
        categories = poster.get_categories()
        tags = poster.get_tags()
        
        print(f"📁 Categories: {len(categories)}")
        print(f"🏷️  Tags: {len(tags)}")
    else:
        print("❌ Connection failed!")
        sys.exit(1)

def create_post(args):
    """Create a new post"""
    config = load_config()
    poster = WordPressAutoPoster(config)
    
    # Load content from file or use arguments
    if args.content_file:
        with open(args.content_file, 'r', encoding='utf-8') as f:
            content = f.read()
    else:
        content = args.content or "Default post content."
    
    # Parse categories and tags
    categories = args.categories.split(',') if args.categories else []
    tags = args.tags.split(',') if args.tags else []
    
    # Parse schedule time
    schedule_time = None
    if args.schedule:
        if args.schedule == 'tomorrow':
            schedule_time = datetime.now() + timedelta(days=1)
        else:
            try:
                schedule_time = datetime.fromisoformat(args.schedule)
            except ValueError:
                print("Invalid date format. Use ISO format (YYYY-MM-DD HH:MM:SS)")
                sys.exit(1)
    
    # Create post
    post_data = {
        'title': args.title,
        'content': content,
        'categories': categories,
        'tags': tags,
        'status': args.status,
        'schedule_time': schedule_time
    }
    
    if args.keywords:
        post_data['keywords'] = args.keywords.split(',')
    
    if args.meta_description:
        post_data['meta_description'] = args.meta_description
    
    post_id = poster.create_post(**post_data)
    
    if post_id:
        print(f"✅ Post created successfully! ID: {post_id}")
        
        if schedule_time:
            print(f"⏰ Scheduled for: {schedule_time}")
    else:
        print("❌ Failed to create post!")
        sys.exit(1)

def list_posts(args):
    """List posts from WordPress"""
    config = load_config()
    poster = WordPressAutoPoster(config)
    
    posts = poster.get_posts(limit=args.limit, status=args.status)
    
    if posts:
        print(f"\n📝 Found {len(posts)} posts (status: {args.status}):\n")
        
        for post in posts:
            title = post['title']['rendered']
            date = post['date']
            post_id = post['id']
            status = post['status']
            
            print(f"ID: {post_id} | {status} | {date}")
            print(f"Title: {title}")
            print("-" * 50)
    else:
        print("❌ No posts found!")

def upload_media(args):
    """Upload media file"""
    config = load_config()
    poster = WordPressAutoPoster(config)
    
    media_id = poster.upload_media(args.file, args.title)
    
    if media_id:
        print(f"✅ Media uploaded successfully! ID: {media_id}")
    else:
        print("❌ Failed to upload media!")
        sys.exit(1)

def batch_create(args):
    """Create multiple posts from JSON file"""
    config = load_config()
    poster = WordPressAutoPoster(config)
    
    try:
        with open(args.file, 'r', encoding='utf-8') as f:
            posts_data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError) as e:
        print(f"❌ Error loading posts file: {e}")
        sys.exit(1)
    
    created_ids = poster.batch_create_posts(posts_data)
    
    print(f"✅ Successfully created {len(created_ids)} out of {len(posts_data)} posts!")
    
    if created_ids:
        print("Created post IDs:", ", ".join(map(str, created_ids)))

def update_post(args):
    """Update an existing post"""
    config = load_config()
    poster = WordPressAutoPoster(config)
    
    update_data = {}
    
    if args.title:
        update_data['title'] = args.title
    
    if args.content_file:
        with open(args.content_file, 'r', encoding='utf-8') as f:
            update_data['content'] = f.read()
    elif args.content:
        update_data['content'] = args.content
    
    if args.categories:
        update_data['categories'] = args.categories.split(',')
    
    if args.tags:
        update_data['tags'] = args.tags.split(',')
    
    if args.status:
        update_data['status'] = args.status
    
    if not update_data:
        print("❌ No update data provided!")
        sys.exit(1)
    
    success = poster.update_post(args.post_id, **update_data)
    
    if success:
        print(f"✅ Post {args.post_id} updated successfully!")
    else:
        print(f"❌ Failed to update post {args.post_id}!")
        sys.exit(1)

def delete_post(args):
    """Delete a post"""
    config = load_config()
    poster = WordPressAutoPoster(config)
    
    confirm = input(f"Are you sure you want to delete post {args.post_id}? (y/N): ")
    
    if confirm.lower() in ['y', 'yes']:
        success = poster.delete_post(args.post_id)
        
        if success:
            print(f"✅ Post {args.post_id} deleted successfully!")
        else:
            print(f"❌ Failed to delete post {args.post_id}!")
            sys.exit(1)
    else:
        print("Deletion cancelled.")

def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(description='WordPress Auto-Poster CLI')
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Test connection
    parser_test = subparsers.add_parser('test', help='Test WordPress connection')
    parser_test.set_defaults(func=test_connection)
    
    # Create post
    parser_create = subparsers.add_parser('create', help='Create a new post')
    parser_create.add_argument('title', help='Post title')
    parser_create.add_argument('-c', '--content', help='Post content')
    parser_create.add_argument('-f', '--content-file', help='File containing post content')
    parser_create.add_argument('--categories', help='Comma-separated category names')
    parser_create.add_argument('--tags', help='Comma-separated tag names')
    parser_create.add_argument('--status', choices=['draft', 'publish', 'future'], 
                              default='draft', help='Post status (default: draft)')
    parser_create.add_argument('--schedule', help='Schedule time (ISO format or "tomorrow")')
    parser_create.add_argument('--keywords', help='Comma-separated SEO keywords')
    parser_create.add_argument('--meta-description', help='Meta description for SEO')
    parser_create.set_defaults(func=create_post)
    
    # List posts
    parser_list = subparsers.add_parser('list', help='List posts')
    parser_list.add_argument('-l', '--limit', type=int, default=10, help='Number of posts to show')
    parser_list.add_argument('-s', '--status', choices=['draft', 'publish', 'future', 'any'],
                           default='publish', help='Post status filter (default: publish)')
    parser_list.set_defaults(func=list_posts)
    
    # Upload media
    parser_upload = subparsers.add_parser('upload', help='Upload media file')
    parser_upload.add_argument('file', help='Path to media file')
    parser_upload.add_argument('--title', help='Media title')
    parser_upload.set_defaults(func=upload_media)
    
    # Batch create
    parser_batch = subparsers.add_parser('batch', help='Create multiple posts from JSON')
    parser_batch.add_argument('file', help='JSON file containing posts data')
    parser_batch.set_defaults(func=batch_create)
    
    # Update post
    parser_update = subparsers.add_parser('update', help='Update existing post')
    parser_update.add_argument('post_id', type=int, help='Post ID to update')
    parser_update.add_argument('-t', '--title', help='New title')
    parser_update.add_argument('-c', '--content', help='New content')
    parser_update.add_argument('-f', '--content-file', help='File containing new content')
    parser_update.add_argument('--categories', help='Comma-separated category names')
    parser_update.add_argument('--tags', help='Comma-separated tag names')
    parser_update.add_argument('--status', choices=['draft', 'publish', 'future'], 
                              help='New post status')
    parser_update.set_defaults(func=update_post)
    
    # Delete post
    parser_delete = subparsers.add_parser('delete', help='Delete a post')
    parser_delete.add_argument('post_id', type=int, help='Post ID to delete')
    parser_delete.set_defaults(func=delete_post)
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    try:
        args.func(args)
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()