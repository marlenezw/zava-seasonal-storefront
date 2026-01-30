# Zava Design Instructions

These design instructions apply to all work on the Zava Seasonal Storefront.

## Brand Colors (MUST USE)

```css
:root {
  --zava-white: #FFFFFF;
  --zava-black: #0A0C0C;
  --zava-light-blue: #9EC9D9;
  --zava-slate: #183D4C;
}
```

| Color | Hex | Usage |
|-------|-----|-------|
| White | `#FFFFFF` | Text on dark backgrounds |
| Black | `#0A0C0C` | Primary backgrounds, headers |
| Light Blue | `#9EC9D9` | CTAs, accents, highlights |
| Slate | `#183D4C` | Secondary backgrounds |

## Seasonal Accent Colors

These colors appear in **images only** (hero banners, product images), not in website CSS:

| Season | Accent | Hex |
|--------|--------|-----|
| Winter | Icy Blue | `#A8D5E5` |
| Spring | Fresh Green | `#7ED957` |
| Summer | Warm Orange | `#FFB347` |
| Fall | Warm Tan | `#D4A574` |

## Typography

- **Headlines**: Bold, uppercase for impact
- **Body**: Clean, readable sans-serif
- **Font Stack**: `'Inter', system-ui, -apple-system, sans-serif`

## Layout Principles

1. **Mobile-first**: Design for 375px, then scale up
2. **Max content width**: 1200px centered
3. **Consistent spacing**: Use 8px grid system
4. **Visual hierarchy**: Clear distinction between sections

## Hero Section

- Full-width background image
- Dark overlay on left 30% for text legibility
- Headline: "Go Ahead" (always)
- Subheadline: Seasonal message
- CTA button in Light Blue

## Product Grid

- 3 columns on desktop, 2 on tablet, 1 on mobile
- Card design with subtle shadow
- Image ratio: 1:1 (square)
- Hover state: slight scale + shadow increase

## Do's and Don'ts

### ✅ DO
- Use brand colors consistently
- Maintain generous whitespace
- Keep imagery professional and athletic
- Use high-quality product photos
- Follow accessibility guidelines

### ❌ DON'T
- Use colors outside the brand palette
- Include humans in generated hero images
- Add text to generated images
- Use overly decorative fonts
- Sacrifice readability for aesthetics
