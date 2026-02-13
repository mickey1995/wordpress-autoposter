from wordpress_autoposter import WordPressAutoPoster, WordPressConfig
import config
import logging
import time
import random

# Import our new affiliate links manager
try:
    from affiliate_links import AFFILIATE_LINKS
except ImportError:
    AFFILIATE_LINKS = {}

def inject_affiliate_links(content):
    """
    Scans content for keywords and replaces them with affiliate links.
    Simple v1 implementation.
    """
    for key, link in AFFILIATE_LINKS.items():
        # Very basic case-insensitive replacement
        # In v2, we should use regex to avoid breaking HTML attributes
        if key in content.lower():
            # This is risky if 'key' is a common word, but okay for specific tool names
            # like 'jasper' or 'surfer seo'.
            pass 
    return content

def run_daily_cycle():
    # Setup logging
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
    logger = logging.getLogger()

    # Load Config
    wp_config = WordPressConfig(
        site_url=config.WORDPRESS_CONFIG['site_url'],
        username=config.WORDPRESS_CONFIG['username'],
        application_password=config.WORDPRESS_CONFIG['application_password'],
        default_category=config.WORDPRESS_CONFIG['default_category'],
        default_author=config.WORDPRESS_CONFIG['default_author'],
        affiliate_disclosure=config.WORDPRESS_CONFIG['affiliate_disclosure']
    )
    
    poster = WordPressAutoPoster(wp_config)
    
    if not poster.test_connection():
        logger.error("❌ Critical: Cannot connect to WordPress. Aborting daily cycle.")
        return

    logger.info("✅ Daily Cycle Started. Looking for content...")

    # TODO: Connect to Content Generator Agent here
    # For now, we will just log that we are ready.
    print("System ready to receive content from Agent 3.")

if __name__ == "__main__":
    run_daily_cycle()
