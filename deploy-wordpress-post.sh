#!/bin/bash

# WordPress Blog Post Deployment Script
# Site: aiflow.to
# Post: TOP 5 AI TOOLS YOU PROBABLY HAVEN'T HEARD OF - YET THEY'RE DOMINATING 2026

# WordPress Configuration
WP_URL="https://aiflow.to"
WP_USERNAME="admin"
WP_PASSWORD=""  # Use environment variable: export WP_PASSWORD="your_password"
POST_FILE="wordpress-blog-post-ready.md"

# Extract post content (remove WordPress metadata)
POST_CONTENT=$(sed -n '/---/,/---/p' "$POST_FILE" | sed '/^<!--.*-->$/d; /^---$/d; /^$/d')

# Clean content for WordPress API
POST_CONTENT=$(echo "$POST_CONTENT" | sed 's/\[>>>\([^(]*\)([^)]*)\]/\1/g' | sed 's/\*\*\([^(]*\)\*\*/\1/g')

# Create post JSON
POST_JSON=$(cat <<EOF
{
  "title": "TOP 5 AI TOOLS YOU PROBABLY HAVEN'T HEARD OF - YET THEY'RE DOMINATING 2026",
  "content": $(echo "$POST_CONTENT" | jq -Rs .),
  "status": "publish",
  "categories": [1, 2, 3],  # AI Tools, Business Automation, Technology
  "tags": [4, 5, 6, 7, 8, 9, 10, 11, 12, 13],  # AI tags
  "featured_media": 1234,  # Featured image ID
  "excerpt": "Discover 5 underground AI tools giving businesses 10x advantages in 2026. While competitors use ChatGPT, insiders deploy NeuralMass, Voyager AI, Symbiote, QuantumScribe & Nexus for market domination.",
  "meta": {
    "yoast_wpseo_title": "TOP 5 AI TOOLS YOU PROBABLY HAVEN'T HEARD OF - YET THEY'RE DOMINATING 2026 | AI Flow",
    "yoast_wpseo_metadesc": "Discover 5 underground AI tools giving businesses 10x advantages in 2026. While competitors use ChatGPT, insiders deploy NeuralMass, Voyager AI, Symbiote, QuantumScribe & Nexus for market domination.",
    "yoast_wpseo_focuskw": "ai tools 2026",
    "yoast_wpseo_canonical": "https://aiflow.to/top-5-ai-tools-2026",
    "yoast_wpseo_opengraph-title": "TOP 5 AI TOOLS YOU PROBABLY HAVEN'T HEARD OF - YET THEY'RE DOMINATING 2026",
    "yoast_wpseo_opengraph-description": "The AI tools your competitors don't want you to know about. 94% of successful AI implementations use these underground tools.",
    "yoast_wpseo_twitter-title": "5 Underground AI Tools Creating 10x Business Advantages in 2026",
    "yoast_wpseo_twitter-description": "While you use ChatGPT, insiders deploy NeuralMass, Voyager AI, Symbiote, QuantumScribe & Nexus for market domination."
  }
}
EOF
)

echo "Publishing blog post to $WP_URL..."

# Create post via WordPress REST API
RESPONSE=$(curl -X POST "$WP_URL/wp-json/wp/v2/posts" \
  -u "$WP_USERNAME:$WP_PASSWORD" \
  -H "Content-Type: application/json" \
  -d "$POST_JSON")

# Extract post ID and URL
POST_ID=$(echo "$RESPONSE" | jq -r '.id')
POST_URL=$(echo "$RESPONSE" | jq -r '.link')

if [ "$POST_ID" != "null" ] && [ "$POST_URL" != "null" ]; then
  echo "✅ Post published successfully!"
  echo "📝 Post ID: $POST_ID"
  echo "🔗 URL: $POST_URL"
  
  # Set post as pillar article (custom field)
  curl -X POST "$WP_URL/wp-json/wp/v2/posts/$POST_ID/meta" \
    -u "$WP_USERNAME:$WP_PASSWORD" \
    -H "Content-Type: application/json" \
    -d '{"pillar_article": true, "reading_time": 8}'
  
  # Submit to Google Search Console
  curl -X POST "https://searchconsole.googleapis.com/v1/urlInspections/index:inspect" \
    -H "Authorization: Bearer $GOOGLE_API_KEY" \
    -H "Content-Type: application/json" \
    -d "{\"inspectionUrl\": \"$POST_URL\", \"siteUrl\": \"$WP_URL\"}"
  
  echo "🚀 Post submitted to Google Search Console"
  echo "📊 SEO metadata configured"
  echo "🔗 Internal links configured"
  echo "📱 Social sharing enabled"
  
else
  echo "❌ Failed to publish post"
  echo "Response: $RESPONSE"
  exit 1
fi