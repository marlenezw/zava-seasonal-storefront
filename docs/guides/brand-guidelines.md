# Zava Brand Guidelines

Official brand guidelines for maintaining consistency across the Zava Seasonal Storefront.

## Table of Contents

- [Brand Identity](#brand-identity)
- [Color Palette](#color-palette)
- [Typography](#typography)
- [Imagery Standards](#imagery-standards)
- [Voice and Tone](#voice-and-tone)
- [Design Principles](#design-principles)

---

## Brand Identity

**Zava** is a premium smart fiber athletic wear brand focused on tech-forward innovation and peak performance.

### Brand Tagline

**"Go Ahead"** - This is the core brand message and must always be used as the primary headline on the storefront.

### Brand Values

- **Innovation** - Cutting-edge smart fiber technology
- **Performance** - Optimized for athletes at every level
- **Intelligence** - Data-driven athletic wear
- **Premium Quality** - High-end materials and construction

---

## Color Palette

### Primary Brand Colors

These colors are used consistently in the website CSS and remain unchanged across all seasons.

| Color | Hex | RGB | Usage |
|-------|-----|-----|-------|
| **Zava Black** | `#0A0C0C` | rgb(10, 12, 12) | Primary backgrounds, headers |
| **Zava Slate** | `#183D4C` | rgb(24, 61, 76) | Secondary backgrounds, cards |
| **Zava Light Blue** | `#9EC9D9` | rgb(158, 201, 217) | CTAs, accents, highlights |
| **Zava White** | `#FFFFFF` | rgb(255, 255, 255) | Text on dark backgrounds |

**CSS Variables:**
```css
:root {
  --zava-white: #FFFFFF;
  --zava-black: #0A0C0C;
  --zava-light-blue: #9EC9D9;
  --zava-slate: #183D4C;
}
```

### Seasonal Accent Colors

These colors are used **ONLY in images** (hero banners and product images), not in website CSS. They change based on the current season.

| Season | Accent Color | Hex | RGB | Mood |
|--------|--------------|-----|-----|------|
| **Winter** | Icy Blue | `#A8D5E5` | rgb(168, 213, 229) | Cool, crisp |
| **Spring** | Fresh Green | `#7ED957` | rgb(126, 217, 87) | Energetic, renewal |
| **Summer** | Warm Orange | `#FFB347` | rgb(255, 179, 71) | Vibrant, peak energy |
| **Fall** | Warm Tan | `#D4A574` | rgb(212, 165, 116) | Grounded, preparation |

### Special Occasion Colors

| Occasion | Accent Color | Hex | RGB |
|----------|--------------|-----|-----|
| **Football Season** | Orange | `#E85D04` | rgb(232, 93, 4) |
| **Valentine's Day** | Coral Red | `#FF6B6B` | rgb(255, 107, 107) |

---

## Typography

### Primary Font

**Inter** - Modern, clean sans-serif font

```css
font-family: 'Inter', system-ui, -apple-system, sans-serif;
```

### Fallback Stack
```css
font-family: system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', 
             Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
```

### Type Scale

| Element | Size | Weight | Transform |
|---------|------|--------|-----------|
| Hero Headline | 48-72px | 700 (Bold) | Uppercase |
| Section Headers | 32-40px | 700 (Bold) | Uppercase |
| Product Names | 18-24px | 600 (Semi-bold) | None |
| Body Text | 16-18px | 400 (Regular) | None |
| Small Text | 14px | 400 (Regular) | None |

### Typography Rules

1. **Headlines**: Bold, uppercase for impact
2. **Subheadlines**: Sentence case, medium weight
3. **Body Text**: Readable, sufficient line-height (1.5-1.6)
4. **Call-to-Action**: Bold, clear, actionable language

---

## Imagery Standards

### Hero Banner Images

**Requirements:**
- ✅ Abstract athletic/tech composition
- ✅ Flowing fabric textures and smart fiber mesh patterns
- ✅ Dynamic motion lines suggesting speed
- ✅ Seasonal accent color PROMINENTLY visible
- ✅ Dark left side (30%) for text overlay
- ✅ Premium, tech-forward aesthetic

**Prohibitions:**
- ❌ NO humans, people, faces, or athletes
- ❌ NO text, words, letters, or typography
- ❌ NO logos or brand marks
- ❌ NO cluttered backgrounds

### Product Images

**Requirements:**
- ✅ Clean, isolated product on neutral background
- ✅ Seasonal accent color as lighting or background element
- ✅ High quality, professional presentation
- ✅ Consistent angle and lighting across products
- ✅ Square aspect ratio (1:1)

**Prohibitions:**
- ❌ NO people or models wearing the products
- ❌ NO text or price tags in the image
- ❌ NO distracting backgrounds

### Image Specifications

| Type | Dimensions | Format | Max Size |
|------|-----------|--------|----------|
| Hero Banner | 1920x800px | PNG | 500KB |
| Product Image | 800x800px | PNG | 200KB |
| Thumbnail | 200x200px | PNG | 50KB |

---

## Voice and Tone

### Brand Voice

**Confident, Innovative, Empowering**

- Use active voice
- Be direct and clear
- Inspire action
- Highlight technology and performance

### Writing Style

**Do:**
- ✅ "Go Ahead. Push your limits."
- ✅ "Smart fiber technology that adapts to you."
- ✅ "Peak performance. Unlimited potential."
- ✅ "Train smarter. Compete harder."

**Don't:**
- ❌ "Maybe you might want to try..."
- ❌ "We think our products are good..."
- ❌ Overly casual or informal language
- ❌ Long, complex sentences

### Seasonal Messaging

| Season | Subheadline | Tone |
|--------|-------------|------|
| Winter | "Stay warm. Stay smart." | Protective, resilient |
| Spring | "Go Ahead. Spring into action." | Energetic, fresh |
| Summer | "Peak performance. Unlimited potential." | Confident, vibrant |
| Fall | "Train smarter. Compete harder." | Focused, determined |

---

## Design Principles

### 1. Tech-Forward Minimalism

- Clean layouts with generous whitespace
- Focus on product and technology
- Avoid clutter and decoration

### 2. Performance-Driven

- Fast loading times
- Responsive design (mobile-first)
- Optimized images

### 3. Consistent Experience

- Maintain brand colors across all seasons
- Use consistent spacing (8px grid system)
- Keep navigation and layout stable

### 4. Accessibility

- WCAG 2.1 AA compliance
- Sufficient color contrast (4.5:1 minimum)
- Keyboard navigation support
- Alt text for all images

### Layout Standards

**Max Content Width:** 1200px centered

**Spacing Scale (8px grid):**
- XS: 8px
- SM: 16px
- MD: 24px
- LG: 32px
- XL: 48px
- 2XL: 64px

**Breakpoints:**
```css
/* Mobile: 375px - 767px */
/* Tablet: 768px - 1023px */
/* Desktop: 1024px+ */
```

---

## Product Catalog Guidelines

### Seasonal Product Selection

Products should be selected based on:
1. **Seasonal relevance** - Appropriate for weather/activities
2. **Sales performance** - Higher sales value products prioritized
3. **Category diversity** - Mix of tops, bottoms, outerwear, accessories
4. **Gender balance** - Include both men's and women's options

### Product Naming

- Use descriptive, benefit-driven names
- Capitalize properly (Title Case)
- Include product type and key feature

**Examples:**
- "Insulated Ski Jacket" ✅
- "Summer Pro Performance Tee" ✅
- "Endurance Cycling Shorts" ✅

---

## Do's and Don'ts Summary

### ✅ Always Do

- Use "Go Ahead" as the main headline
- Keep brand colors consistent in CSS
- Generate hero images WITHOUT humans or text
- Follow seasonal accent colors in images only
- Maintain professional, tech-forward aesthetic
- Test on mobile devices
- Ensure accessibility compliance

### ❌ Never Do

- Change the main headline from "Go Ahead"
- Modify website CSS colors (only image colors change)
- Include humans/people in hero images
- Add text/typography to generated images
- Feature products outside the catalog
- Use decorative fonts or excessive styling
- Sacrifice readability for aesthetics

---

## Resources

- [Seasonal Updates Guide](seasonal-updates.md) - How to update for seasons
- [Image Generation Guide](image-generation.md) - Generate compliant images
- [API Documentation](../api/endpoints.md) - Technical integration

---

**Questions?** Contact the brand team or see the [full brand guide](../../.github/zava-brand-guide.md) in the repository.
