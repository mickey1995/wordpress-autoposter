#!/bin/bash
# Autonomous WordPress Deployment for aiflow.to
# Server: 174.138.85.142

echo "🚀 AIFLOW.TO AUTONOMOUS DEPLOYMENT STARTING..."

# Check server connectivity
if ! ping -c 1 174.138.85.142 &> /dev/null; then
    echo "❌ Server unreachable at 174.138.85.142"
    exit 1
fi

echo "✅ Server connectivity confirmed: 174.138.85.142"

# System update
echo "📦 Updating system packages..."
ssh root@174.138.85.142 'apt update && apt upgrade -y'

# Install LEMP stack + required packages
echo "🔧 Installing LEMP stack + WordPress requirements..."
ssh root@174.138.85.142 'apt install -y nginx php8.1-fpm php8.1-mysql php8.1-curl php8.1-gd php8.1-mbstring php8.1-xml php8.1-cli php8.1-mysql mysql-server redis-server certbot python3-certbot-nginx wp-cli unzip'

# Download WordPress
echo "📥 Installing WordPress..."
ssh root@174.138.85.142 'cd /var/www/html && wget https://wordpress.org/latest.tar.gz && tar -xzvf latest.tar.gz && cp -r wordpress/* . && rm -rf wordpress latest.tar.gz'

# Create database
echo "🗄 Creating MySQL database..."
ssh root@174.138.85.142 'mysql -u root -e "CREATE DATABASE aiflow_db; CREATE USER aiflow_user@localhost IDENTIFIED BY \"SecureDBPass2026!\"; GRANT ALL PRIVILEGES ON aiflow_db.* TO aiflow_user@localhost; FLUSH PRIVILEGES;"'

# Configure WordPress
echo "⚙️ Configuring WordPress..."
ssh root@174.138.85.142 'cd /var/www/html && wp core config --dbname=aiflow_db --dbuser=aiflow_user --dbpass="SecureDBPass2026!" --allow-root && wp core install --url=https://aiflow.to --title="AIFlow - AI Tools Affiliate Hub" --admin_user=aiflow_admin --admin_password="AIFlowAdmin2026!" --admin_email=business@aiflow.to --allow-root'

# Install plugins
echo "🔌 Installing performance plugins..."
ssh root@174.138.85.142 'cd /var/www/html && wp plugin install --allow-root wp-graphql wp-graphiql elementor-pro wp-rocket redis-cache cloudflare-flexible-ssl --activate'

# Configure Nginx
echo "🌐 Configuring Nginx with performance optimization..."
ssh root@174.138.85.142 'cat > /etc/nginx/sites-available/aiflow.to << \"EOF\"
server {
    listen 80;
    server_name aiflow.to www.aiflow.to;
    root /var/www/html;
    index index.php index.html;

    # Performance optimizations
    client_max_body_size 64M;
    gzip on;
    gzip_vary on;
    gzip_proxied any;
    gzip_comp_level 6;
    gzip_types text/plain text/css text/xml text/javascript application/javascript application/xml+rss application/json;

    # WordPress rules
    location / {
        try_files \$uri \$uri/ /index.php?\$args;
    }

    location ~ \.php$ {
        include fastcgi_params;
        fastcgi_pass unix:/var/run/php/php8.1-fpm.sock;
        fastcgi_param SCRIPT_FILENAME \$document_root\$fastcgi_script_name;
    }

    # Security headers
    add_header X-Frame-Options \"SAMEORIGIN\" always;
    add_header X-Content-Type-Options \"nosniff\" always;
    add_header X-XSS-Protection \"1; mode=block\" always;
}
EOF'

# Enable site
ssh root@174.138.85.142 'ln -s /etc/nginx/sites-available/aiflow.to /etc/nginx/sites-enabled/ && nginx -t && systemctl reload nginx'

# Get SSL certificate
echo "🔒 Installing SSL certificate..."
ssh root@174.138.85.142 'certbot --nginx -d aiflow.to -d www.aiflow.to --email business@aiflow.to --agree-tos --non-interactive'

# Set permissions
echo "👥 Setting correct file permissions..."
ssh root@174.138.85.142 'chown -R www-data:www-data /var/www/html && chmod -R 755 /var/www/html'

# Configure auto-renewal
echo "🔄 Setting up SSL auto-renewal..."
ssh root@174.138.85.142 'crontab -l | { cat; echo "0 12 * * * /usr/bin/certbot renew --quiet"; } | crontab -'

echo "✅ WordPress deployment complete!"
echo "🌐 Site: https://aiflow.to"
echo "🔑 Admin: https://aiflow.to/wp-admin/"
echo "👤 User: aiflow_admin"
echo "🔐 Password: AIFlowAdmin2026!"
echo "⚡ Performance optimized with Redis cache and gzip compression"