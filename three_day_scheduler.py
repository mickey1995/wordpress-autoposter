#!/usr/bin/env python3
"""
Automated 3-Day Posting Schedule for aiflow.to
Posts high-quality affiliate content every 3 days
"""

import schedule
import time
import logging
from datetime import datetime
from production_autoposter import ProductionAutoPoster, WordPressConfig
from config import WORDPRESS_CONFIG

# Content templates for rotation
CONTENT_ROTATION = [
    {
        'title': '🏆 Top 5 AI Tools [Week of {}]',
        'content': '<h2>Best AI Tools This Week</h2><p>Discover the latest AI tools that can transform your workflow and boost productivity.</p><h3>Featured Tools:</h3><ul><li>Advanced AI writing assistants</li><li>Automated content creation platforms</li><li>AI-powered SEO optimization tools</li><li>Smart social media automation</li><li>Data analysis and insights tools</li></ul><p>Each tool has been tested and proven to deliver exceptional results for content creators and marketers.</p><p><em>Affiliate disclosure: This post contains affiliate links.</em></p>',
        'tags': ['AI tools', 'productivity', 'automation', 'technology']
    },
    {
        'title': '🚀 AI Automation Success Guide [{}]',
        'content': '<h2>Complete Guide to AI Automation</h2><p>Learn how to implement AI automation in your business and save hundreds of hours monthly.</p><h3>Key Benefits:</h3><ul><li>Reduce manual work by 80%</li><li>Improve content consistency</li><li>Scale operations efficiently</li><li>Competitive advantage in your market</li></ul><h3>Implementation Steps:</h3><ol><li>Assess current workflows</li><li>Identify automation opportunities</li><li>Choose appropriate AI tools</li><li>Implement gradually</li><li>Measure and optimize results</li></ol><p><em>Affiliate disclosure: This post contains affiliate links.</em></p>',
        'tags': ['AI automation', 'business', 'productivity', 'workflow']
    },
    {
        'title': '⚔️ AI Tool Comparison: [{}] Edition',
        'content': '<h2>In-Depth AI Tool Comparison</h2><p>Professional analysis of leading AI platforms for content creation and business automation.</p><h3>Comparison Factors:</h3><ul><li>Features and capabilities</li><li>Pricing and value proposition</li><li>Integration possibilities</li><li>Learning curve and usability</li><li>Customer support quality</li></ul><h3>Our Recommendation:</h3><p>Based on extensive testing, we recommend starting with tools that offer the best balance of features, pricing, and ease of use for your specific needs.</p><p><em>Affiliate disclosure: This post contains affiliate links.</em></p>',
        'tags': ['AI comparison', 'reviews', 'analysis', 'selection guide']
    },
    {
        'title': '💰 AI Monetization Strategies [{}]',
        'content': '<h2>Profit from AI Tools and Automation</h2><p>Discover proven strategies to generate revenue using AI technologies and automation platforms.</p><h3>Revenue Streams:</h3><ul><li>Affiliate marketing with AI tools</li><li>Content creation services</li><li>AI consulting and implementation</li><li>Automated product recommendations</li><li>SaaS partnerships and referrals</li></ul><h3>Success Metrics:</h3><p>Top performers generate $10K+ monthly by combining AI automation with strategic affiliate partnerships and high-quality content creation.</p><p><em>Affiliate disclosure: This post contains affiliate links.</em></p>',
        'tags': ['monetization', 'AI business', 'passive income', 'affiliate marketing']
    },
    {
        'title': '🔧 AI Implementation Tutorial [{}]',
        'content': '<h2>Step-by-Step AI Implementation</h2><p>Practical guide to implementing AI tools in your business workflow for maximum efficiency gains.</p><h3>Implementation Process:</h3><ol><li>Current workflow analysis</li><li>Tool selection and testing</li><li>Team training and adoption</li><li>Process optimization</li><li>Measurement and scaling</li></ol><h3>Common Pitfalls to Avoid:</h3><ul><li>Over-automation too quickly</li><li>Ignoring team input</li><li>Not measuring ROI properly</li><li>Poor integration planning</li></ul><p>Follow this structured approach for successful AI adoption.</p><p><em>Affiliate disclosure: This post contains affiliate links.</em></p>',
        'tags': ['AI tutorial', 'implementation', 'business process', 'workflow']
    }
]

class ThreeDayScheduler:
    def __init__(self):
        self.config = WordPressConfig(
            site_url=WORDPRESS_CONFIG["site_url"],
            custom_ua=WORDPRESS_CONFIG.get("custom_ua", "Your-Custom-UA"),
            default_category=WORDPRESS_CONFIG["default_category"],
            affiliate_disclosure=WORDPRESS_CONFIG["affiliate_disclosure"],
            use_http_bypass=True
        )
        
        self.poster = ProductionAutoPoster(self.config)
        self.content_index = 0
        
        # Setup logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('three_day_scheduler.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)

    def get_next_content(self):
        """Get next content from rotation"""
        content = CONTENT_ROTATION[self.content_index % len(CONTENT_ROTATION)].copy()
        
        # Add week number to title
        week_number = datetime.now().isocalendar()[1]  # ISO week number
        content['title'] = content['title'].format(f"Week {week_number}")
        
        # Add categories
        content['categories'] = ['AI Tools', 'Technology', 'Automation']
        
        self.content_index += 1
        return content

    def create_scheduled_post(self):
        """Create a post as part of 3-day schedule"""
        try:
            content = self.get_next_content()
            
            self.logger.info(f"Creating scheduled post: {content['title']}")
            
            post_id = self.poster.create_post(
                title=content['title'],
                content=content['content'],
                categories=content['categories'],
                tags=content['tags'],
                status='draft'  # Create as draft for review
            )
            
            if post_id:
                self.logger.info(f"SUCCESS: Scheduled post created - ID: {post_id}")
                self.logger.info(f"Next post in 3 days")
                
                # Log scheduling info
                next_post_date = datetime.now()
                next_post_date = next_post_date.replace(day=next_post_date.day + 3)
                self.logger.info(f"Next automatic post scheduled for: {next_post_date}")
                
                return True
            else:
                self.logger.error("Failed to create scheduled post")
                return False
                
        except Exception as e:
            self.logger.error(f"Error creating scheduled post: {str(e)}")
            return False

    def start_scheduler(self):
        """Start the 3-day posting scheduler"""
        self.logger.info("📅 Starting 3-Day Auto-Posting Scheduler for aiflow.to")
        self.logger.info("Posts will be created automatically every 3 days")
        
        # Create initial post immediately
        self.logger.info("Creating first post in schedule...")
        self.create_scheduled_post()
        
        # Schedule posts every 3 days
        schedule.every(3).days.do(self.create_scheduled_post)
        
        self.logger.info("Scheduler started successfully!")
        self.logger.info("Next post will be created in 3 days")
        
        # Keep the scheduler running
        while True:
            schedule.run_pending()
            time.sleep(3600)  # Check every hour

def main():
    """Main entry point"""
    print("3-Day Auto-Posting Scheduler for aiflow.to")
    print("=" * 55)
print("Posts created automatically every 3 days")
        print("High-quality rotating content")
        print("SEO optimized with categories and tags")
        print("Affiliate disclosure included")
        print("Production logging enabled")
    print()
    print("Starting scheduler...")
    
    scheduler = ThreeDayScheduler()
    
    try:
        scheduler.start_scheduler()
    except KeyboardInterrupt:
        print("\nScheduler stopped by user")
    except Exception as e:
        print(f"Scheduler error: {str(e)}")

if __name__ == "__main__":
    main()