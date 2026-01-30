---
name: calendar
description: Use this skill to view calendar events, create meetings, and check for seasonal storefront update reminders from the marketing team. Can automatically trigger seasonal-changes workflow when reminders are found.
---

# Calendar Skill

Manage calendar events and monitor for seasonal storefront update reminders from the marketing team.

## Quick Start

```bash
# Regular calendar query
python .github/skills/calendar/agent.py "what meetings do I have today?"

# Check for seasonal update reminders (next 7 days)
python .github/skills/calendar/agent.py --check-seasonal

# Check and auto-trigger seasonal updates
python .github/skills/calendar/agent.py --check-seasonal 14 --auto-trigger
```

## Capabilities

### Standard Calendar Operations
- List calendars
- View calendar events
- Get calendar view for date ranges
- Create new meetings/events
- Update existing events
- Delete events

### Seasonal Storefront Monitoring (NEW)

The calendar skill can monitor for marketing team reminders about seasonal website updates.

**Keywords it looks for:**
- Seasons: "winter", "spring", "summer", "fall", "autumn"
- Website: "storefront", "hero banner", "website update", "collection launch"
- Occasions: "football season", "valentine", "new year", "back to school"

**What happens when a seasonal event is found:**
1. Extracts the season/occasion from the event
2. Reports the event details (title, date, description)
3. If `--auto-trigger` is used, automatically runs the seasonal-changes workflow

## Usage

### Check Calendar for Seasonal Reminders

```bash
# Check next 7 days (default)
python .github/skills/calendar/agent.py --check-seasonal

# Check next 14 days
python .github/skills/calendar/agent.py --check-seasonal 14

# Check and automatically trigger seasonal update
python .github/skills/calendar/agent.py --check-seasonal 7 --auto-trigger
```

### Regular Calendar Queries

```bash
python .github/skills/calendar/agent.py "what meetings do I have today?"
python .github/skills/calendar/agent.py "show me my calendar for next week"
python .github/skills/calendar/agent.py "create a meeting tomorrow at 2pm called Team Sync"
```

## Trigger Phrases

**For seasonal monitoring:**
- "Check calendar for seasonal updates"
- "Any website update reminders this week?"
- "Check if marketing scheduled any storefront changes"
- "Look for seasonal campaign reminders"

**For regular calendar:**
- "What meetings do I have today?"
- "Show me my calendar"
- "Create a meeting tomorrow at 2pm"
- "Schedule a call with..."
- "What's on my calendar this week?"

## Workflow Integration

When a seasonal event is detected and `--auto-trigger` is enabled:

1. **Calendar Check** → Finds event: "Summer Collection Launch - Update Storefront"
2. **Season Extraction** → Identifies: "Summer 2026"
3. **Triggers** → `seasonal-changes/agent.py "Summer 2026"`
4. **Result** → Hero banner + product images regenerated, config updated

## Example Output

```
🗓️  Checking calendar for seasonal updates (next 7 days)...
============================================================

Found calendar events:

1. **Summer Storefront Update**
   - Date: 2026-02-15
   - Description: "Update website to summer collection"
   - Season: Summer 2026

📅 Found seasonal event for: Summer 2026

🚀 Triggering seasonal update for: Summer 2026
==================================================
✅ Step 1: Seasonal accent color: #FFB347
✅ Step 2: Selected products: Pro Performance Tee, Endurance Cycling Shorts, Lightweight Running Shoes
...
✅ Version saved to versions/summer-2026/

Preview: http://localhost:3000
```

## Environment

- **Microsoft 365 MCP Server**: For calendar access
- **seasonal-changes skill**: Triggered for storefront updates
- **image_gen.py**: Used by seasonal-changes for image generation
