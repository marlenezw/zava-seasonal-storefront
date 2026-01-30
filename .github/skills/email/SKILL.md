---
name: email
description: Use this skill when the user wants to read or send emails, manage contacts, or view their inbox. This skill handles all email-related tasks including drafting brand partnership outreach emails.
---

# Email Skill

**Important**: This skill does NOT handle calendar events or meeting scheduling. For calendar-related requests, use the calendar skill instead.

## Instructions

1. Run the email agent script located in this skill's directory:
   ```bash
   python .github/skills/email/agent.py "<user's request>"
   ```

2. The script will connect to Microsoft 365 and perform the requested email operation.

3. Present the results to the user in a clear, organized format.

## Trigger Phrases

This skill should be activated when the user says things like:
- "Show me my emails"
- "Send an email to..."
- "Create a draft email"
- "What's in my inbox?"
- "Read my latest email"
- "Check my email"
- "Send a message to..."
- "Who emailed me today?"
- "Save this email as a draft"
- "Draft an outreach email to [brand]"
- "Email [brand] about a partnership"
- "Send a pitch to [contact]"

## Capabilities

- List and read emails
- Send emails
- Create draft emails
- Manage contacts
- Search emails
- View email folders
- Draft brand partnership outreach emails

## Outreach Email Workflow

When drafting partnership/sponsor outreach emails:

1. **Gather context first:**
   - Check if pitch deck exists: `brand-assets/pitch-decks/{company}/{Company}_Pitch.pptx`
   - Check brand-config.json for `website_live_url`
   - Use any brand profile document from `created_docs/brand-profiles/`

2. **Draft email with:**
   - Personalized introduction referencing the brand's values/campaigns
   - Brief pitch of what the influencer offers
   - Mention the attached pitch deck
   - Include website link if available
   - Clear call-to-action

3. **Attachment handling:**
   - Note the pitch deck path for manual attachment
   - The email will include a note: "📎 Attach: [path to pitch deck]"

## Domain Boundaries

- ❌ Cannot schedule Calendar events or meeting scheduling (use calendar skill)