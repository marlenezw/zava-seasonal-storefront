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

        // Clear existing content
        container.innerHTML = '';
        
        // Create elements safely without innerHTML
        heroProducts.forEach(product => {
            const card = document.createElement('div');
            card.className = 'hero-product-card';
            
            const img = document.createElement('img');
            img.src = product.imagePath || 'images/products/placeholder.webp';
            img.alt = product.name;
            img.className = 'hero-product-img';
            img.onerror = function() { this.src = 'images/products/placeholder.webp'; };
            
            const name = document.createElement('div');
            name.className = 'hero-product-name';
            name.textContent = product.name;
            
            const price = document.createElement('div');
            price.className = 'hero-product-price';
            price.textContent = `$${product.unitPrice}`;
            
            card.appendChild(img);
            card.appendChild(name);
            card.appendChild(price);
            container.appendChild(card);
        });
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

        // Render product grid safely
        const grid = document.getElementById('product-grid');
        if (!grid) return;

        // Clear existing content
        grid.innerHTML = '';
        
        // Create elements safely without innerHTML
        highlightProducts.forEach(product => {
            const card = document.createElement('div');
            card.className = 'product-card';
            
            // Add badge if present
            if (product.badge) {
                const badge = document.createElement('span');
                badge.className = 'product-badge';
                badge.textContent = product.badge;
                card.appendChild(badge);
            }
            
            const img = document.createElement('img');
            img.src = product.imagePath || 'images/products/placeholder.webp';
            img.alt = product.name;
            img.className = 'product-image';
            img.onerror = function() { this.src = 'images/products/placeholder.webp'; };
            
            const info = document.createElement('div');
            info.className = 'product-info';
            
            const category = document.createElement('div');
            category.className = 'product-category';
            category.textContent = product.category;
            
            const name = document.createElement('div');
            name.className = 'product-name';
            name.textContent = product.name;
            
            const price = document.createElement('div');
            price.className = 'product-price';
            price.textContent = `$${product.unitPrice}`;
            
            const cta = document.createElement('a');
            cta.href = '#';
            cta.className = 'product-cta';
            cta.textContent = 'Quick Shop';
            
            info.appendChild(category);
            info.appendChild(name);
            info.appendChild(price);
            info.appendChild(cta);
            
            card.appendChild(img);
            card.appendChild(info);
            grid.appendChild(card);
        });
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

    async searchProducts(query) {
        try {
            const response = await fetch('/api/search', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ query, top_k: 12 })
            });
            
            if (!response.ok) {
                throw new Error('Search request failed');
            }
            
            return await response.json();
        } catch (error) {
            console.error('Search error:', error);
            throw error;
        }
    }

    renderSearchResults(products) {
        const container = document.getElementById('search-results');
        if (!container) return;

        // Clear existing content
        container.innerHTML = '';
        container.classList.remove('hidden');

        if (!products || products.length === 0) {
            const noResults = document.createElement('p');
            noResults.className = 'no-results';
            noResults.textContent = 'No products found. Try a different search term.';
            container.appendChild(noResults);
            return;
        }

        // Create product cards
        products.forEach(product => {
            const card = document.createElement('div');
            card.className = 'product-card';
            
            const img = document.createElement('img');
            img.src = product.imagePath || 'images/products/placeholder.webp';
            img.alt = product.name;
            img.className = 'product-image';
            img.onerror = function() { this.src = 'images/products/placeholder.webp'; };
            
            const info = document.createElement('div');
            info.className = 'product-info';
            
            const category = document.createElement('div');
            category.className = 'product-category';
            category.textContent = product.category;
            
            const name = document.createElement('div');
            name.className = 'product-name';
            name.textContent = product.name;
            
            const price = document.createElement('div');
            price.className = 'product-price';
            const priceValue = typeof product.unitPrice === 'number' ? product.unitPrice : 0;
            price.textContent = `$${priceValue.toFixed(2)}`;
            
            const cta = document.createElement('a');
            cta.href = '#';
            cta.className = 'product-cta';
            cta.textContent = 'Quick Shop';
            
            info.appendChild(category);
            info.appendChild(name);
            info.appendChild(price);
            info.appendChild(cta);
            
            card.appendChild(img);
            card.appendChild(info);
            container.appendChild(card);
        });

        // Scroll to results
        container.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }

    initSearch() {
        const input = document.getElementById('search-input');
        const btn = document.getElementById('search-btn');
        const results = document.getElementById('search-results');

        if (!input || !btn || !results) {
            console.error('Search elements not found');
            return;
        }

        const performSearch = async () => {
            const query = input.value.trim();
            if (!query) {
                results.classList.add('hidden');
                return;
            }

            try {
                btn.textContent = 'Searching...';
                btn.disabled = true;

                const data = await this.searchProducts(query);
                this.renderSearchResults(data.results);
            } catch (error) {
                results.classList.remove('hidden');
                results.innerHTML = '<p class="no-results">Search failed. Please try again.</p>';
            } finally {
                btn.textContent = 'Search';
                btn.disabled = false;
            }
        };

        btn.addEventListener('click', performSearch);
        input.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                performSearch();
            }
        });
    }
}

// Initialize on DOM load
document.addEventListener('DOMContentLoaded', () => {
    window.zavaStorefront = new ZavaStorefront();
    window.zavaStorefront.initSearch();
});
