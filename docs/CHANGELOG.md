# Changelog

All notable changes to the Zava Seasonal Storefront will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Comprehensive documentation in `docs/` directory
  - Brand guidelines documentation (`docs/guides/brand-guidelines.md`)
  - Image generation guide (`docs/guides/image-generation.md`)
  - Complete API endpoint documentation with SSE examples
  - Status and health endpoint documentation
- Docs agent for documentation management
- Security agent for vulnerability scanning

### Changed
- Updated API documentation to reflect actual endpoints
  - `/api/season` (POST) for seasonal updates with SSE streaming
  - `/api/status` (GET) for agent status checks
  - `/api/health` (GET) for health monitoring
  - Removed references to non-existent `/api/seasonal-update` and `/api/stream-seasonal-update`
- Corrected setup guide with accurate endpoint listing
- Enhanced seasonal updates guide with SSE usage examples

### Fixed
- Fixed incorrect API endpoint names in documentation
- Removed broken links to non-existent files (development/contributing.md)
- Corrected all cross-references in documentation

### Fixed
- GitHub Actions workflow: Added retry logic with exponential backoff to handle Azure Container App race conditions during deployment

### Removed
- Redundant `image_gen.py` symlink from project root (file lives in `.github/skills/*/`)

---

## [1.0.0] - 2026-01-31

### Added
- Initial release of Zava Seasonal Storefront
- Dynamic seasonal theming (Winter, Spring, Summer, Fall)
- AI-powered hero banner generation
- AI-powered product image generation
- Semantic search API using Azure OpenAI embeddings
- Flask backend with SSE streaming
- Responsive storefront design
- Chat widget for customer interaction
- Product catalog with 12 athletic wear items
- Seasonal configuration system
- Version backup functionality

### Product Catalog
- Team Sports Backpack
- Insulated Ski Jacket
- Lightweight Running Shoes
- Endurance Cycling Shorts
- Thermal Cycling Jacket
- All-Weather Base Layer
- Corporate Training Hoodie
- Summer Pro Performance Tee
- Snow Trail Gloves

### Skills
- `seasonal-changes` - Automated seasonal storefront updates
- `product-image-generator` - AI product image generation
- `semantic-search` - Natural language product search

### Agents
- Builder Agent - Frontend development
- Planner Agent - Project planning
- Reviewer Agent - Code review
- Tester Agent - Quality assurance
- Docs Agent - Documentation

### Brand Guidelines
- Primary colors: #0A0C0C (black), #183D4C (slate), #9EC9D9 (light blue)
- Seasonal accent colors defined for each season
- "Go Ahead" tagline established

---

## Version History

| Version | Date | Highlights |
|---------|------|------------|
| 1.0.0 | 2026-01-31 | Initial release with full seasonal theming |

---

## Upcoming Features

- [ ] Customer accounts and authentication
- [ ] Shopping cart functionality
- [ ] Order management system
- [ ] Email notifications
- [ ] Analytics dashboard
- [ ] Multi-language support

---

[Unreleased]: https://github.com/marlenezw/zava-seasonal-storefront/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/marlenezw/zava-seasonal-storefront/releases/tag/v1.0.0
