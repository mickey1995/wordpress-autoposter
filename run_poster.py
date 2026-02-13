from wordpress_autoposter import WordPressAutoPoster, WordPressConfig
import config
import logging

def main():
    # Setup config object from config.py dictionary
    wp_config = WordPressConfig(
        site_url=config.WORDPRESS_CONFIG['site_url'],
        username=config.WORDPRESS_CONFIG['username'],
        application_password=config.WORDPRESS_CONFIG['application_password'],
        default_category=config.WORDPRESS_CONFIG['default_category'],
        default_author=config.WORDPRESS_CONFIG['default_author'],
        affiliate_disclosure=config.WORDPRESS_CONFIG['affiliate_disclosure']
    )

    print(f"Initializing AutoPoster for {wp_config.site_url}...")
    print(f"User: {wp_config.username}")
    
    poster = WordPressAutoPoster(wp_config)
    
    if poster.test_connection():
        print("✅ Connection SUCCESSFUL!")
        
        # Try to get categories to ensure read access
        cats = poster.get_categories()
        print(f"Found {len(cats)} categories.")
        
        # Try to get tags
        tags = poster.get_tags()
        print(f"Found {len(tags)} tags.")
        
    else:
        print("❌ Connection FAILED. Check credentials.")

if __name__ == "__main__":
    main()
