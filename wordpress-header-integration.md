# WordPress Header Integration - Agent 6 Tracking

## 🎯 SIMPLE METHOD: Insert Headers and Footers Plugin

### Step 1: Install Plugin
1. **Plugins** → **Add New**
2. **Search**: "Insert Headers and Footers"
3. **Install** → **Activate**
4. **Settings**: Insert Headers and Footers → Header section

### Step 2: Add Tracking Code
```html
<!-- Paste this code in Header section -->
<script>
(function(a,i,s,y,g,c,m,f){a['GoogleAnalyticsObject']=r;i[r]=i[r]||function(){
(i[r].q=i[r].q||[]).push(arguments)},i[r].l=1*new Date();m=s.createElement(o),g=s.getElementsByTagName(o)[0];a.async=1;a.src=g;m.parentNode.insertBefore(a,m)
})(window,document,'script','https://www.google-analytics.com/analytics.js','ga');

ga('create', 'G-5LG9SS5JW1', 'auto');
ga('require', 'ec');
ga('require', 'linkid');
ga('set', 'dimension1', 'affiliate_marketing');
ga('set', 'dimension2', 'ai_tools_niche');
ga('send', 'pageview');

// Affiliate Link Click Tracking
document.addEventListener('click', function(e) {
    var target = e.target.closest('a');
    if (target && target.href.includes('aiflow.to/go/')) {
        var product = target.href.replace('https://aiflow.to/go/', '');
        ga('ec:addProduct', {
            'id': product,
            'name': product.replace(/-/g, ' ').toUpperCase(),
            'category': 'ai_tools'
        });
        ga('ec:setAction', 'click');
        ga('ec:set', 'fieldObject', 'list', 'AIFlow Affiliate Products');
        ga('send', 'event', 'Affiliate', 'Click', product);
    }
});
</script>
```

### Step 3: Save and Test
1. **Save Changes**: Click "Save" button
2. **Test Website**: Visit aiflow.to
3. **Check Console**: F12 → Network tab → Look for G-5LG9SS5JW1
4. **Success**: Real-time tracking active

## 🔍 Alternative: Theme Header File
If you prefer direct theme editing:
1. **Appearance** → **Theme Editor**
2. **Select header.php** (or similar file)
3. **Add code**: Before </head> tag
4. **Update File**: Save changes

## ⚠️ Backup First!
Before editing any theme files:
1. **WordPress Backup**: Plugins → Add New → "Backup"
2. **Theme Backup**: Export current theme
3. **Test Site**: Verify everything works after changes

## 🎯 Expected Results
After adding tracking code:
- Real-time affiliate link monitoring
- Conversion tracking active
- Google Analytics data flowing
- Revenue attribution working

## 🚀 Next Steps
1. Verify tracking is working
2. Publish first 5 pillar articles
3. Set up Pretty Links for /go/ structure
4. Begin social media automation