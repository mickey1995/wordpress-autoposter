from wordpress_autoposter import WordPressAutoPoster, WordPressConfig
import config
import os

def main():
    # Setup config
    wp_config = WordPressConfig(
        site_url=config.WORDPRESS_CONFIG['site_url'],
        username=config.WORDPRESS_CONFIG['username'],
        application_password=config.WORDPRESS_CONFIG['application_password'],
        default_category=config.WORDPRESS_CONFIG['default_category'],
        default_author=config.WORDPRESS_CONFIG['default_author'],
        affiliate_disclosure=config.WORDPRESS_CONFIG['affiliate_disclosure']
    )

    poster = WordPressAutoPoster(wp_config)
    
    # Read the markdown file
    file_path = r"C:\Users\micka\OneDrive\Documents\affilate\5-ai-marketing-tools-2026-viral-blog-post.md"
    
    with open(file_path, 'r', encoding='utf-8') as f:
        raw_content = f.read()
    
    # Parse title (first line) and content
    lines = raw_content.split('\n')
    title = lines[0].replace('# ', '').strip()
    content_lines = lines[1:]
    
    # Convert markdown to HTML (basic conversion for now)
    # Ideally use a library, but simple replacement works for headers/bold
    content = '\n'.join(content_lines)
    content = content.replace('## ', '<h2>').replace('### ', '<h3>')
    # Close tags roughly (imperfect but functional for test)
    # Actually, let's just use the text as is, the poster has format_content_for_seo
    # but the poster expects HTML body. 
    # Let's do a very basic MD->HTML convert
    
    import markdown # Attempt to import if available, else fallback
    try:
        html_content = markdown.markdown(content)
    except ImportError:
        print("Markdown lib not found, sending raw text wrapped in p")
        html_content = f"<pre>{content}</pre>"

    print(f"Publishing: {title}...")

    post_id = poster.create_post(
        title=title,
        content=html_content,
        categories=['AI Tools', 'Marketing'],
        tags=['AI Marketing', 'Tools 2026', 'Automation'],
        status='publish'
    )

    if post_id:
        print(f"SUCCESS! Post published. ID: {post_id}")
        print(f"URL: {wp_config.site_url}/?p={post_id}")
    else:
        print("FAILED to publish.")

if __name__ == "__main__":
    main()
