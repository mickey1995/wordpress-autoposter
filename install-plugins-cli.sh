#!/bin/bash
# WordPress Plugin Installation via WP-CLI - Execute on server

echo "🚀 AIFLOW.PLUGIN INSTALLATION STARTING..."

# Install essential plugins for autonomous affiliate marketing
echo "🔌 Installing performance plugins..."
wp plugin install wp-rocket --activate
wp plugin install wp-super-cache --activate

echo "🎨 Installing page builder..."
wp plugin install elementor-pro --activate

echo "🔗 Installing affiliate tools..."
wp plugin install pretty-links --activate
wp plugin install redirection --activate

echo "📊 Installing SEO tools..."
wp plugin install rank-math --activate

echo "📈 Installing analytics..."
wp plugin install google-analytics-for-wordpress --activate

echo "✅ All essential plugins installed and activated!"

# Configure basic settings
echo "⚙️ Configuring plugin settings..."

# WP Rocket settings
wp option update wp-rocket_cache_timezone 'UTC'
wp option update wp-rocket_cache_mobile '1'

# Elementor settings
wp option update elementor_disable_color_schemes '1'

# Pretty Links configuration
wp option update pretty-link_default_redirect_type '301'

echo "🎉 Plugin installation complete!"
echo "🌐 Visit: https://aiflow.to/wp-admin/ to configure advanced settings"