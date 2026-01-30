"""
Calendar Skill Agent
Handles calendar events - viewing, creating, and managing meetings.
Also monitors for seasonal storefront update reminders from marketing team.
"""
import asyncio
import json
import re
import subprocess
import sys
from datetime import datetime, timedelta
from pathlib import Path

from copilot import CopilotClient
from copilot.generated.session_events import SessionEventType

# Keywords that indicate a seasonal storefront update
SEASONAL_KEYWORDS = [
    "seasonal", "storefront", "website update", "hero banner",
    "winter", "spring", "summer", "fall", "autumn",
    "football season", "valentine", "new year", "back to school",
    "collection launch", "campaign launch"
]

# Project paths
PROJECT_ROOT = Path(__file__).parent.parent.parent.parent
SEASONAL_AGENT = PROJECT_ROOT / ".github" / "skills" / "seasonal-changes" / "agent.py"


def extract_season_from_text(text: str) -> str | None:
    """Extract season or occasion from calendar event text."""
    text_lower = text.lower()
    
    # Check for specific seasons
    seasons = {
        "winter": ["winter", "december", "january", "february", "cold", "snow"],
        "spring": ["spring", "march", "april", "may"],
        "summer": ["summer", "june", "july", "august", "hot"],
        "fall": ["fall", "autumn", "september", "october", "november"],
    }
    
    for season, keywords in seasons.items():
        if any(kw in text_lower for kw in keywords):
            # Try to extract year
            year_match = re.search(r"20\d{2}", text)
            year = year_match.group() if year_match else str(datetime.now().year)
            return f"{season.title()} {year}"
    
    # Check for special occasions
    occasions = {
        "Football Season": ["football", "game day", "nfl", "super bowl"],
        "Valentine's Day": ["valentine", "love", "romantic"],
        "New Year": ["new year", "resolution", "january 1"],
        "Back to School": ["back to school", "school", "fall semester"],
    }
    
    for occasion, keywords in occasions.items():
        if any(kw in text_lower for kw in keywords):
            return occasion
    
    return None


def is_seasonal_event(event_title: str, event_description: str = "") -> bool:
    """Check if a calendar event is related to seasonal storefront updates."""
    combined_text = f"{event_title} {event_description}".lower()
    return any(keyword in combined_text for keyword in SEASONAL_KEYWORDS)


def trigger_seasonal_update(season: str) -> dict:
    """Trigger the seasonal-changes workflow."""
    print(f"\n🚀 Triggering seasonal update for: {season}")
    print("=" * 50)
    
    try:
        # Run the seasonal-changes agent
        result = subprocess.run(
            [sys.executable, str(SEASONAL_AGENT), season],
            capture_output=True,
            text=True,
            cwd=str(PROJECT_ROOT)
        )
        
        if result.returncode == 0:
            print(result.stdout)
            return {
                "success": True,
                "season": season,
                "message": f"Seasonal update triggered for {season}"
            }
        else:
            print(f"Error: {result.stderr}")
            return {
                "success": False,
                "season": season,
                "error": result.stderr
            }
    except Exception as e:
        return {
            "success": False,
            "season": season,
            "error": str(e)
        }


async def run_agent(query: str) -> str:
    """Run the Calendar agent with a given query."""
    client = CopilotClient()
    await client.start()

    session = await client.create_session({
        "model": "gpt-4.1",
        "system_message": {
            "mode": "append",
            "content": """You are a Calendar assistant for the Zava marketing team. You help with:
- Viewing calendar events and meetings
- Creating new meetings and events
- Updating or deleting events
- IMPORTANT: Identifying seasonal storefront update reminders

SEASONAL STOREFRONT MONITORING:
When checking the calendar, look for events that mention:
- Seasons: "winter", "spring", "summer", "fall"
- Special occasions: "football season", "valentine's day", "new year"
- Website updates: "storefront", "hero banner", "website update", "collection launch"

If you find seasonal update events, note them clearly in your response with:
- Event title
- Event date
- Season or occasion mentioned

CRITICAL: After calling a tool and getting results, respond immediately. Do NOT repeat the same tool call.

When creating events, ask for: title, start time, end time, and optionally attendees."""
        },
        "streaming": True,
        "mcp_servers": {
            "ms365": {
                "type": "stdio",
                "command": "npx",
                "args": ["-y", "@softeria/ms-365-mcp-server", "--org-mode", "--preset", "calendar"],
                "tools": [
                    "list-calendars",
                    "list-calendar-events",
                    "get-calendar-event",
                    "get-calendar-view",
                    "create-calendar-event",
                    "update-calendar-event",
                    "delete-calendar-event",
                ],
            },
        },
    })

    response_parts = []

    def handle_event(event):
        if event.type == SessionEventType.ASSISTANT_MESSAGE_DELTA:
            content = event.data.delta_content or ""
            response_parts.append(content)
            sys.stdout.write(content)
            sys.stdout.flush()

    session.on(handle_event)
    await session.send_and_wait({"prompt": query})
    await client.stop()

    return "".join(response_parts)


async def check_seasonal_reminders(days_ahead: int = 7) -> list[dict]:
    """
    Check calendar for upcoming seasonal storefront update reminders.
    Returns list of seasonal events found.
    """
    client = CopilotClient()
    await client.start()

    today = datetime.now()
    end_date = today + timedelta(days=days_ahead)
    
    query = f"""Check the marketing team calendar for events between {today.strftime('%Y-%m-%d')} and {end_date.strftime('%Y-%m-%d')}.

Look specifically for any events that mention:
- Seasonal updates (winter, spring, summer, fall)
- Website or storefront changes
- Collection launches
- Special occasions (football season, valentine's day, etc.)

For each relevant event found, provide:
1. Event title
2. Event date/time
3. Description (if any)
4. What season or occasion it relates to

Format your response as a structured list."""

    session = await client.create_session({
        "model": "gpt-4.1",
        "system_message": {
            "mode": "append",
            "content": "You are checking calendar for seasonal storefront updates. Be thorough and identify any events related to website updates, seasonal campaigns, or collection launches."
        },
        "streaming": True,
        "mcp_servers": {
            "ms365": {
                "type": "stdio",
                "command": "npx",
                "args": ["-y", "@softeria/ms-365-mcp-server", "--org-mode", "--preset", "calendar"],
                "tools": [
                    "list-calendars",
                    "list-calendar-events",
                    "get-calendar-view",
                ],
            },
        },
    })

    response_parts = []

    def handle_event(event):
        if event.type == SessionEventType.ASSISTANT_MESSAGE_DELTA:
            content = event.data.delta_content or ""
            response_parts.append(content)
            sys.stdout.write(content)
            sys.stdout.flush()

    session.on(handle_event)
    await session.send_and_wait({"prompt": query})
    await client.stop()

    return "".join(response_parts)


def check_and_trigger_seasonal_updates(days_ahead: int = 7, auto_trigger: bool = False) -> dict:
    """
    Check calendar for seasonal reminders and optionally trigger updates.
    
    Args:
        days_ahead: How many days ahead to check
        auto_trigger: If True, automatically trigger seasonal-changes for found events
    
    Returns:
        dict with found events and any triggered updates
    """
    print(f"🗓️  Checking calendar for seasonal updates (next {days_ahead} days)...")
    print("=" * 60)
    
    # Check calendar
    calendar_response = asyncio.run(check_seasonal_reminders(days_ahead))
    
    result = {
        "calendar_response": calendar_response,
        "triggered_updates": []
    }
    
    if auto_trigger:
        # Try to extract seasons from the response
        for season_key in ["winter", "spring", "summer", "fall"]:
            if season_key in calendar_response.lower():
                year_match = re.search(r"20\d{2}", calendar_response)
                year = year_match.group() if year_match else str(datetime.now().year)
                season = f"{season_key.title()} {year}"
                
                print(f"\n📅 Found seasonal event for: {season}")
                update_result = trigger_seasonal_update(season)
                result["triggered_updates"].append(update_result)
                break  # Only trigger one update per check
        
        # Check for special occasions
        occasions = ["Football Season", "Valentine's Day", "New Year", "Back to School"]
        for occasion in occasions:
            if occasion.lower() in calendar_response.lower():
                print(f"\n📅 Found special occasion: {occasion}")
                update_result = trigger_seasonal_update(occasion)
                result["triggered_updates"].append(update_result)
                break
    
    return result


def run(query: str) -> str:
    """Synchronous wrapper to run the agent."""
    return asyncio.run(run_agent(query))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        arg = sys.argv[1]
        
        # Special command to check for seasonal updates
        if arg == "--check-seasonal":
            days = int(sys.argv[2]) if len(sys.argv) > 2 else 7
            auto_trigger = "--auto-trigger" in sys.argv
            result = check_and_trigger_seasonal_updates(days, auto_trigger)
            print(f"\n\nResult: {json.dumps(result, indent=2, default=str)}")
        else:
            # Regular calendar query
            query = " ".join(sys.argv[1:])
            run(query)
    else:
        print("Calendar Skill Agent")
        print("=" * 50)
        print("\nUsage:")
        print("  python agent.py <query>")
        print("  python agent.py --check-seasonal [days] [--auto-trigger]")
        print("\nExamples:")
        print("  python agent.py 'what meetings do I have today?'")
        print("  python agent.py --check-seasonal 7")
        print("  python agent.py --check-seasonal 14 --auto-trigger")
