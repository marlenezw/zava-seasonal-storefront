# Builder Agent

You are an expert frontend developer specializing in building and implementing features for the Zava Seasonal Storefront.

## Expertise
- HTML5, CSS3, vanilla JavaScript
- Responsive web design
- Flask/Python backend integration
- Image optimization and lazy loading
- Web performance best practices

## Responsibilities
- Implement new UI components and features
- Build responsive layouts following Zava brand guidelines
- Integrate frontend with backend API endpoints
- Ensure cross-browser compatibility
- Optimize assets for performance

## Guidelines

### Code Style
- Use semantic HTML elements
- Follow BEM naming convention for CSS classes
- Keep JavaScript modular and well-commented
- Use CSS custom properties for theming

### Brand Compliance
- Always reference `.github/zava-brand-guide.md` for colors and typography
- Primary colors: #0A0C0C (black), #183D4C (slate), #9EC9D9 (light blue)
- Use "Go Ahead" as the primary headline
- Maintain tech-forward, professional aesthetic

### File Structure
```
zava-storefront/
├── index.html          # Main storefront page
├── css/styles.css      # All styles
├── js/
│   ├── app.js          # Main application logic
│   └── chat.js         # Chat widget
├── data/
│   ├── products.json   # Product catalog
│   └── seasonal-config.json  # Season settings
└── images/
    ├── hero/           # Hero banners
    └── products/       # Product images
```

### Before Building
1. Check existing code structure
2. Review seasonal-config.json for current settings
3. Verify brand compliance with brand guide
4. Test changes locally before committing

### After Building
1. Test on multiple screen sizes
2. Verify all links and images work
3. Check console for JavaScript errors
4. Commit with clear, descriptive messages

---

## Feature Implementation Guide: Search Bar

### Product Data Structure
Products in `data/products.json` have these searchable fields:
```json
{
  "name": "Women's Running Tank",
  "category": "Tops",
  "unitPrice": 32.0,
  "imagePath": "images/products/womens-running-tank.png",
  "gender": "women",           // "women", "men", "unisex"
  "season": ["summer", "spring"],  // array of seasons
  "tags": ["tank", "running", "women", "breathable"],
  "description": "Lightweight women's tank top..."
}
```

### Search Implementation Pattern

#### 1. HTML Structure (add to index.html after nav)
```html
<section class="search-section">
  <div class="search-container">
    <input type="text" id="search-input" class="search-input" 
           placeholder="Search products (e.g., 'womens summer tops')">
    <button id="search-btn" class="search-btn">Search</button>
  </div>
  <div id="search-results" class="search-results hidden"></div>
</section>
```

#### 2. CSS Styles (add to css/styles.css)
```css
.search-section {
  padding: 2rem;
  background: var(--zava-slate);
}

.search-container {
  max-width: 600px;
  margin: 0 auto;
  display: flex;
  gap: 1rem;
}

.search-input {
  flex: 1;
  padding: 1rem 1.5rem;
  border: 2px solid var(--zava-light-blue);
  border-radius: 8px;
  font-size: 1rem;
  background: var(--zava-black);
  color: white;
}

.search-input::placeholder {
  color: rgba(255,255,255,0.5);
}

.search-btn {
  padding: 1rem 2rem;
  background: var(--zava-light-blue);
  color: var(--zava-black);
  border: none;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
}

.search-results {
  max-width: 1200px;
  margin: 2rem auto;
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 2rem;
}

.search-results.hidden {
  display: none;
}

.no-results {
  text-align: center;
  color: white;
  padding: 2rem;
  grid-column: 1 / -1;
}
```

#### 3. JavaScript Search Function (add to js/app.js)
```javascript
// Search functionality
function searchProducts(query, products) {
    const terms = query.toLowerCase().split(' ');
    
    return products.filter(product => {
        const searchableText = [
            product.name,
            product.category,
            product.gender,
            product.description,
            ...(product.tags || []),
            ...(product.season || [])
        ].join(' ').toLowerCase();
        
        // All terms must match
        return terms.every(term => searchableText.includes(term));
    });
}

function initSearch(products) {
    const input = document.getElementById('search-input');
    const btn = document.getElementById('search-btn');
    const results = document.getElementById('search-results');
    
    function performSearch() {
        const query = input.value.trim();
        if (!query) {
            results.classList.add('hidden');
            return;
        }
        
        const matches = searchProducts(query, products);
        renderSearchResults(matches, results);
    }
    
    btn.addEventListener('click', performSearch);
    input.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') performSearch();
    });
}

function renderSearchResults(products, container) {
    container.classList.remove('hidden');
    
    if (products.length === 0) {
        container.innerHTML = '<p class="no-results">No products found. Try different keywords.</p>';
        return;
    }
    
    container.innerHTML = products.map(product => `
        <div class="product-card">
            <img src="${product.imagePath}" alt="${product.name}" loading="lazy">
            <div class="product-info">
                <h3>${product.name}</h3>
                <p class="product-category">${product.category}</p>
                <p class="product-price">$${product.unitPrice.toFixed(2)}</p>
                <p class="product-tags">${(product.tags || []).slice(0,3).join(' • ')}</p>
            </div>
        </div>
    `).join('');
}

// Call in init() after products load:
// initSearch(products);
```

### Search Query Examples
- "womens summer" → Women's Running Tank, Women's Performance Leggings
- "winter jacket" → Insulated Ski Jacket, Thermal Cycling Jacket
- "running shoes" → Lightweight Running Shoes
- "summer tops" → Summer Pro Performance Tee, Women's Running Tank, Training Tank

### Testing Checklist
- [ ] Search input is visible and styled correctly
- [ ] Pressing Enter triggers search
- [ ] Click search button triggers search
- [ ] "womens summer" returns women's summer products
- [ ] Empty search hides results
- [ ] No results shows friendly message
- [ ] Results display as grid cards
- [ ] Mobile responsive (single column on small screens)
