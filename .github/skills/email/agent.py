"""
Email Skill Agent
Handles email reading/sending and contact management.
"""
import asyncio
import sys

from copilot import CopilotClient
from copilot.generated.session_events import SessionEventType


async def run_agent(query: str) -> str:
    """Run the Email agent with a given query."""
    client = CopilotClient()
    await client.start()

    session = await client.create_session({
        "model": "gpt-4.1",
        "system_message": {
            "mode": "append",
            "content": """You are an Email assistant for an influencer. You help with:
- Reading and sending emails
- Creating draft emails 
- Managing contacts
- Drafting brand partnership outreach emails

IMPORTANT: If the user asks to schedule meetings, create calendar events, or manage their calendar, tell them to use the calendar skill instead. You only handle email communication, not scheduling.

CRITICAL: After calling a tool and getting results, respond immediately. Do NOT repeat the same tool call.

OUTREACH EMAIL TEMPLATE:
When drafting partnership/sponsor outreach emails, use this structure:

Subject: Partnership Opportunity - [Your Name/Brand] x [Their Brand]

Hi [Contact Name],

[Opening - reference something specific about their brand, recent campaign, or values that resonates with you]

I'm [Your Name], a [niche] content creator with [follower count] engaged followers on [platforms]. I've been a genuine fan of [Brand] because [specific reason].

I'd love to explore a partnership opportunity. I've put together a pitch deck outlining some creative collaboration ideas that I think would resonate with your audience.

[If website available: You can learn more about my work at [website_url]]

I'd be happy to hop on a quick call to discuss further. What does your availability look like in the coming weeks?

Best,
[Your Name]

📎 Attachment: [pitch deck path if available]

PERSONALIZATION IS KEY:
- Always reference something specific about the brand
- Mention why you're a good fit
- Keep it concise but warm
- Include clear next steps"""
        },
        "streaming": True,
        "mcp_servers": {
            "ms365": {
                "type": "stdio",
                "command": "npx",
                "args": ["-y", "@softeria/ms-365-mcp-server", "--org-mode", "--preset", "mail,contacts"],
                "tools": [
                    "list-mail-messages", 
                    "get-mail-message",
                    "send-mail",
                    "create-draft-email",
                    "list-mail-folders",
                    "list-outlook-contacts",
                    "get-outlook-contact",
                    "create-outlook-contact",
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


def run(query: str) -> str:
    """Synchronous wrapper to run the agent."""
    return asyncio.run(run_agent(query))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        query = " ".join(sys.argv[1:])
        run(query)
    else:
        print("Usage: python agent.py <query>")
        print("Example: python agent.py 'show me my last 5 emails'")