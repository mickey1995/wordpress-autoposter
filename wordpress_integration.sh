#!/bin/bash
# Quick WordPress Integration Script for Agent 6

echo "🚀 Agent 6 WordPress Integration for aiflow.to"
echo "=============================================="

# Detect WordPress installation
WP_PATH="/var/www/aiflow.to"
if [ -d "$WP_PATH/wp-content" ]; then
    echo "✅ WordPress found at $WP_PATH"
else
    echo "❌ WordPress not found. Please install WordPress first."
    exit 1
fi

# Backup current theme header and footer
THEME_NAME=$(basename $(ls -d $WP_PATH/wp-content/themes/*/ | head -1))
echo "📋 Using theme: $THEME_NAME"

if [ -f "$WP_PATH/wp-content/themes/$THEME_NAME/header.php" ]; then
    cp "$WP_PATH/wp-content/themes/$THEME_NAME/header.php" "$WP_PATH/wp-content/themes/$THEME_NAME/header.php.backup"
    echo "✅ Backed up header.php"
fi

if [ -f "$WP_PATH/wp-content/themes/$THEME_NAME/footer.php" ]; then
    cp "$WP_PATH/wp-content/themes/$THEME_NAME/footer.php" "$WP_PATH/wp-content/themes/$THEME_NAME/footer.php.backup"
    echo "✅ Backed up footer.php"
fi

# Add tracking script to header
echo "📝 Adding tracking script to header..."
cat >> "$WP_PATH/wp-content/themes/$THEME_NAME/header.php" << 'EOF'

<!-- Agent 6 Tracking Script -->
<script src="/tracking/tracking-pixels.js" data-site-id="aiflow_to" data-api-endpoint="/api/track-conversion" defer></script>
EOF

# Add conversion tracking to footer
echo "📝 Adding conversion tracking to footer..."
cat >> "$WP_PATH/wp-content/themes/$THEME_NAME/footer.php" << 'EOF'

<!-- Agent 6 Conversion Tracking -->
<script>
// Initialize enhanced tracking
if (typeof AIFlowTracker !== 'undefined') {
    AIFlowTracker.init({
        siteId: 'aiflow_to',
        apiEndpoint: '/api/track-conversion',
        autoTrack: true,
        debug: false
    });
    
    // Track affiliate clicks automatically
    document.addEventListener('DOMContentLoaded', function() {
        const affiliateLinks = document.querySelectorAll('a[href*="/go/"], .affiliate-link');
        affiliateLinks.forEach(link => {
            link.addEventListener('click', function() {
                AIFlowTracker.trackConversion({
                    type: 'affiliate_click',
                    productId: this.dataset.product || 'unknown',
                    source: 'affiliate_link',
                    campaign: this.dataset.campaign || 'default'
                });
            });
        });
    });
}
</script>
EOF

# Add functions.php integration
if [ -f "$WP_PATH/wp-content/themes/$THEME_NAME/functions.php" ]; then
    cp "$WP_PATH/wp-content/themes/$THEME_NAME/functions.php" "$WP_PATH/wp-content/themes/$THEME_NAME/functions.php.backup"
    echo "✅ Backed up functions.php"
    
    cat >> "$WP_PATH/wp-content/themes/$THEME_NAME/functions.php" << 'EOF'

// Agent 6 Conversion Tracking Functions
function aiflow_track_conversion($product_id, $conversion_value = 0, $type = 'sale') {
    echo "<script>
    if (typeof AIFlowTracker !== 'undefined') {
        AIFlowTracker.trackConversion({
            type: '$type',
            value: $conversion_value,
            productId: '$product_id',
            source: 'wordpress_site',
            campaign: 'affiliate_program'
        });
    }
    </script>";
}

// Auto-track WooCommerce purchases
add_action('woocommerce_thankyou', 'aiflow_track_woocommerce_purchase', 10, 1);
function aiflow_track_woocommerce_purchase($order_id) {
    $order = wc_get_order($order_id);
    $total = $order->get_total();
    
    echo "<script>
    if (typeof AIFlowTracker !== 'undefined') {
        AIFlowTracker.trackConversion({
            type: 'purchase',
            value: $total,
            productId: 'woocommerce_order_$order_id',
            source: 'woocommerce',
            campaign: 'purchase_completion'
        });
    }
    </script>";
}

// Create affiliate link shortcode
add_shortcode('affiliate_link', 'aiflow_affiliate_link_shortcode');
function aiflow_affiliate_link_shortcode($atts) {
    $atts = shortcode_atts([
        'product' => '',
        'slug' => '',
        'text' => 'Click Here',
        'class' => 'affiliate-link',
        'campaign' => 'shortcode'
    ], $atts);
    
    $slug = $atts['slug'] ?: $atts['product'];
    return "<a href=\"/go/$slug\" class=\"{$atts['class']}\" data-product=\"{$atts['product']}\" data-campaign=\"{$atts['campaign']}\">{$atts['text']}</a>";
}
EOF
fi

# Create .htaccess for tracking directory
echo "⚙️ Configuring .htaccess for tracking..."
mkdir -p "$WP_PATH/tracking"
cat > "$WP_PATH/tracking/.htaccess" << 'EOF'
# Agent 6 Tracking Directory
Options -Indexes
<Files "*.js">
    Header set Cache-Control "public, max-age=3600"
    Header set Access-Control-Allow-Origin "*"
</Files>
EOF

# Test tracking script accessibility
echo "🧪 Testing tracking script accessibility..."
if [ -f "$WP_PATH/tracking/tracking-pixels.js" ]; then
    echo "✅ Tracking script exists"
else
    echo "❌ Tracking script missing. Copy from deployment files..."
    cp tracking-pixels.js "$WP_PATH/tracking/"
fi

# Create sample affiliate links
echo "📝 Creating sample affiliate links page..."
cat > "$WP_PATH/affiliate-resources.html" << 'EOF'
<!DOCTYPE html>
<html>
<head>
    <title>Affiliate Resources - Agent 6</title>
</head>
<body>
    <h1>Affiliate Link Examples</h1>
    
    <h2>Shortcode Usage (WordPress)</h2>
    <p>[affiliate_link product="jasper_ai" slug="jasper-ai" text="Get Jasper AI"]</p>
    <p>[affiliate_link product="copy_ai" slug="copy-ai" text="Try Copy.ai" campaign="review"]</p>
    
    <h2>HTML Usage</h2>
    <p><a href="/go/jasper-ai" class="affiliate-link" data-product="jasper_ai">Jasper AI</a></p>
    <p><a href="/go/copy-ai" class="affiliate-link" data-product="copy_ai" data-campaign="banner">Copy.ai</a></p>
    
    <h2>Conversion Tracking Examples</h2>
    <button onclick="trackTestConversion()">Track Test Conversion</button>
    
    <script>
    function trackTestConversion() {
        AIFlowTracker.trackConversion({
            type: 'sale',
            value: 99.99,
            productId: 'test_product',
            source: 'demo_page',
            campaign: 'test_campaign'
        });
        alert('Test conversion tracked!');
    }
    </script>
</body>
</html>
EOF

# Set proper permissions
echo "🔐 Setting file permissions..."
chown -R www-data:www-data "$WP_PATH/tracking"
chown -R www-data:www-data "$WP_PATH/wp-content/themes/$THEME_NAME"
chmod -R 755 "$WP_PATH/tracking"
chmod 644 "$WP_PATH/tracking"/*.js

echo ""
echo "🎉 WordPress Integration Complete!"
echo "=================================="
echo ""
echo "✅ Tracking script added to theme header"
echo "✅ Conversion tracking added to theme footer"
echo "✅ Functions.php updated with conversion tracking"
echo "✅ Sample affiliate resources page created"
echo ""
echo "📊 Test your integration:"
echo "1. Visit your WordPress site"
echo "2. Check browser console for 'AIFlow Tracker initialized'"
echo "3. Visit /affiliate-resources.html for examples"
echo "4. Use shortcode [affiliate_link product=\"test\" text=\"Test\"] in posts"
echo ""
echo "🔍 Verify tracking:"
echo "curl -X POST https://aiflow.to/api/track-conversion -H 'Content-Type: application/json' -d '{\"event_id\":\"test\",\"conversion_type\":\"click\",\"value\":0}'"
echo ""
echo "📈 Dashboard: https://dashboard.aiflow.to"