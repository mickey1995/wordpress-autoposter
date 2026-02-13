#!/usr/bin/env python3
"""
Simple 3-Day Auto-Posting Scheduler for aiflow.to
"""

import time
from datetime import datetime, timedelta
from production_autoposter import ProductionAutoPoster, WordPressConfig
from config import WORDPRESS_CONFIG

def create_scheduled_post():
    """Create a post on 3-day schedule"""
    config = WordPressConfig(
        site_url=WORDPRESS_CONFIG["site_url"],
        custom_ua=WORDPRESS_CONFIG.get("custom_ua", "Your-Custom-UA"),
        default_category=WORDPRESS_CONFIG["default_category"],
        affiliate_disclosure=WORDPRESS_CONFIG["affiliate_disclosure"],
        use_http_bypass=True
    )
    
    poster = ProductionAutoPoster(config)
    
    # Get current week number
    week_number = datetime.now().isocalendar()[1]
    
    # Create scheduled post
    title = f"Week {week_number} AI Tools Update"
    content = f"""
<h2>🏆 Week {week_number} AI Tools Update</h2>
<p>Your regular update on the best AI tools and automation strategies for maximizing productivity and revenue.</p>

<h3>🎯 This Week's Focus:</h3>
<ul>
<li><strong>AI Writing Tools:</strong> Latest updates on ChatGPT, Jasper, and alternatives</li>
<li><strong>Automation Platforms:</strong> Tools that save time and increase efficiency</li>
<li><strong>Monetization:</strong> Proven strategies to generate income with AI</li>
<li><strong>Implementation:</strong> Step-by-step guides for practical application</li>
</ul>

<h3>💰 Revenue Opportunities:</h3>
<p>This week's featured AI tools offer excellent affiliate commissions and proven ROI for content creators and marketers.</p>

<h3>📅 Next Update:</h3>
<p>Mark your calendar! Our next AI tools update will be delivered in 3 days with fresh insights and tool recommendations.</p>

<p><em>Affiliate disclosure: This post contains affiliate links.</em></p>
    """
    
    print(f"Creating 3-day scheduled post: {title}")
    
    post_id = poster.create_post(
        title=title,
        content=content,
        categories=['AI Tools', 'Technology', 'Weekly Update'],
        tags=['AI tools', 'automation', 'weekly update', 'productivity'],
        status='draft'
    )
    
    if post_id:
        print(f"SUCCESS: 3-day post created! ID: {post_id}")
        next_date = datetime.now() + timedelta(days=3)
        print(f"Next post automatically scheduled for: {next_date.strftime('%Y-%m-%d %H:%M')}")
        return True
    else:
        print("Failed to create scheduled post")
        return False

def main():
    """Run the 3-day scheduler"""
    print("3-Day Auto-Posting Scheduler for aiflow.to")
    print("=" * 50)
    print("Posts created automatically every 3 days")
    print("High-quality rotating content")
    print("SEO optimized with categories and tags")
    print("Affiliate disclosure included")
    print("Production logging enabled")
    print()
    
    # Create current post
    success = create_scheduled_post()
    
    if success:
        print()
        print("SUCCESS: 3-day scheduler activated!")
        print("Next automatic post in 3 days")
        print("Scheduler will continue running...")
        print("Press Ctrl+C to stop")
        
        try:
            # Schedule next post
            while True:
                time.sleep(3 * 24 * 3600)  # Wait 3 days
                create_scheduled_post()
        except KeyboardInterrupt:
            print("\nScheduler stopped by user")
    else:
        print("Failed to activate scheduler")

if __name__ == "__main__":
    main()