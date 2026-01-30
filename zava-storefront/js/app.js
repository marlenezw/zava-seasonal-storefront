/**
 * Zava Seasonal Storefront - Main Application
 * Dynamically loads seasonal configuration and products
 */

class ZavaStorefront {
    constructor() {
        this.seasonalConfig = null;
        this.products = [];
        this.init();
    }

    async init() {
        try {
            await this.loadSeasonalConfig();
            await this.loadProducts();
            this.applySeasonalTheme();
            this.renderHero();
            this.renderHighlights();
        } catch (error) {
            console.error('Failed to initialize storefront:', error);
            this.renderFallback();
        }
    }

    async loadSeasonalConfig() {
        const response = await fetch('data/seasonal-config.json');
        this.seasonalConfig = await response.json();
    }

    async loadProducts() {
        const response = await fetch('data/products.json');
        this.products = await response.json();
    }

    applySeasonalTheme() {
        const config = this.seasonalConfig;
        console.log('Applying seasonal theme:', config.theme);
        if (config.theme && config.theme.accentColor) {
            const root = document.documentElement;
            const accent = config.theme.accentColor;
            console.log('Setting accent color to:', accent);
            root.style.setProperty('--seasonal-accent', accent);
            root.style.setProperty('--seasonal-accent-light', this.lightenColor(accent, 20));
            root.style.setProperty('--seasonal-accent-dark', this.darkenColor(accent, 20));
        }
    }

    lightenColor(hex, percent) {
        const num = parseInt(hex.replace('#', ''), 16);
        const amt = Math.round(2.55 * percent);
        const R = Math.min(255, (num >> 16) + amt);
        const G = Math.min(255, ((num >> 8) & 0x00FF) + amt);
        const B = Math.min(255, (num & 0x0000FF) + amt);
        return `#${(1 << 24 | R << 16 | G << 8 | B).toString(16).slice(1)}`;
    }

    darkenColor(hex, percent) {
        const num = parseInt(hex.replace('#', ''), 16);
        const amt = Math.round(2.55 * percent);
        const R = Math.max(0, (num >> 16) - amt);
        const G = Math.max(0, ((num >> 8) & 0x00FF) - amt);
        const B = Math.max(0, (num & 0x0000FF) - amt);
        return `#${(1 << 24 | R << 16 | G << 8 | B).toString(16).slice(1)}`;
    }

    renderHero() {
        const config = this.seasonalConfig;
        
        // Update hero background image
        const heroImg = document.getElementById('hero-bg-img');
        if (heroImg && config.hero.backgroundImage) {
            heroImg.src = config.hero.backgroundImage;
            heroImg.alt = `${config.season} Collection`;
        }

        // Update hero text content
        this.updateElement('season-badge', config.hero.badge);
        this.updateElement('hero-headline', config.hero.headline);
        this.updateElement('hero-subheadline', config.hero.subheadline);
        this.updateElement('hero-cta', config.hero.ctaText);
        
        // Update CTA link
        const ctaLink = document.getElementById('hero-cta');
        if (ctaLink && config.hero.ctaLink) {
            ctaLink.href = config.hero.ctaLink;
        }

        // Render hero featured products
        this.renderHeroProducts(config.hero.featuredProducts);
    }

    renderHeroProducts(featuredProductNames) {
        const container = document.getElementById('hero-products');
        if (!container) return;

        const heroProducts = this.products.filter(p => 
            featuredProductNames.includes(p.name)
        ).slice(0, 3);

        container.innerHTML = heroProducts.map(product => `
            <div class="hero-product-card">
                <img src="${product.imagePath || 'images/products/placeholder.webp'}" 
                     alt="${product.name}" 
                     class="hero-product-img"
                     onerror="this.src='images/products/placeholder.webp'">
                <div class="hero-product-name">${product.name}</div>
                <div class="hero-product-price">$${product.unitPrice}</div>
            </div>
        `).join('');
    }

    renderHighlights() {
        const config = this.seasonalConfig;
        
        // Update highlights header
        this.updateElement('highlights-title', config.highlights.title);
        this.updateElement('highlights-subtitle', config.highlights.subtitle);

        // Filter products based on seasonal config
        const highlightProducts = this.getSeasonalProducts(
            config.highlights.categories,
            config.highlights.maxProducts
        );

        // Render product grid
        const grid = document.getElementById('product-grid');
        if (!grid) return;

        grid.innerHTML = highlightProducts.map(product => `
            <div class="product-card">
                ${product.badge ? `<span class="product-badge">${product.badge}</span>` : ''}
                <img src="${product.imagePath || 'images/products/placeholder.webp'}" 
                     alt="${product.name}" 
                     class="product-image"
                     onerror="this.src='images/products/placeholder.webp'">
                <div class="product-info">
                    <div class="product-category">${product.category}</div>
                    <div class="product-name">${product.name}</div>
                    <div class="product-price">$${product.unitPrice}</div>
                    <a href="#" class="product-cta">Quick Shop</a>
                </div>
            </div>
        `).join('');
    }

    getSeasonalProducts(categories = [], maxProducts = 8) {
        // If specific products are listed, use ONLY those
        const specificProducts = this.seasonalConfig.highlights.products || [];
        if (specificProducts.length > 0) {
            let filtered = this.products.filter(p => 
                specificProducts.includes(p.name)
            );
            return this.processProducts(filtered, maxProducts);
        }
        
        // Fall back to filter products by seasonal categories
        if (!categories || categories.length === 0) {
            return [];
        }
        let filtered = this.products.filter(p => 
            categories.includes(p.category)
        );

        // Remove duplicates by name
        const unique = [];
        const seen = new Set();
        for (const product of filtered) {
            if (!seen.has(product.name)) {
                seen.add(product.name);
                unique.push(product);
            }
        }

        // Sort by total sales (popularity)
        unique.sort((a, b) => (b.totalSalesValue || 0) - (a.totalSalesValue || 0));

        return this.processProducts(unique, maxProducts);
    }

    processProducts(products, maxProducts) {
        // Remove duplicates by name
        const unique = [];
        const seen = new Set();
        for (const product of products) {
            if (!seen.has(product.name)) {
                seen.add(product.name);
                unique.push(product);
            }
        }

        // Add seasonal badges
        const badgeMapping = this.seasonalConfig.highlights.badges || {};
        return unique.slice(0, maxProducts).map((product, index) => ({
            ...product,
            badge: badgeMapping[product.name] || (index < 2 ? 'Seasonal Pick' : null)
        }));
    }

    updateElement(id, content) {
        const element = document.getElementById(id);
        if (element && content) {
            element.textContent = content;
        }
    }

    renderFallback() {
        // Fallback content if data fails to load
        console.log('Rendering fallback content');
        this.updateElement('hero-headline', 'Go Ahead');
        this.updateElement('hero-subheadline', 'Smart Fibers. Infinite Possibilities.');
    }
}

// Initialize on DOM load
document.addEventListener('DOMContentLoaded', () => {
    window.zavaStorefront = new ZavaStorefront();
});
