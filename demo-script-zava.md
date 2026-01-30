# Zava Seasonal Storefront Demo Script
**Duration:** 5 minutes  
**Theme:** AgentHQ + Copilot SDK & CLI for AI-powered e-commerce

---

## Demo Overview

Show the full AgentHQ experience using Zava's smart athletic wear storefront—from kicking off tasks on GitHub, to steering agents, code review, security fixes, and then showcasing custom Copilot SDK skills for AI-powered seasonal updates.

---

## Pre-Demo Setup

1. Zava storefront repo on GitHub with Agents Panel enabled
2. Pre-kicked-off agent sessions (search feature) - one in-progress, one completed
3. A PR with Code Review comments ready
4. Security alerts from Microsoft Defender ready
5. VS Code open with the project
6. Terminal ready with `zava_copilot` venv activated
7. Winter 2026 storefront running at `http://localhost:3000`

---

## Demo Script

### INTRO (20 seconds)

> "A few weeks ago at GitHub Universe, we announced AgentHQ—an agentic platform that unites every agent, making them native to the GitHub flow you already work with. Let me show you what this looks like.
>
> I have a demo app—an e-commerce storefront for Zava, a smart athletic wear brand."

**[Show the Zava storefront at localhost:3000]**

> "It's showing their Winter collection, but it doesn't have any search or filter options to find products. I want to add that functionality. Here's the code repo on GitHub."

---

### PART 1: Kick Off Task from Agents Panel (30 seconds)

**[Open GitHub repo, show Agents Panel]**

> "With the new Agents Panel, I can kick off an agentic task from anywhere on GitHub by just describing what I want and delegating it to the Copilot Coding Agent."

**[Type in Agents Panel: "Add a search bar and category filter to let users search and filter products on the storefront"]**

> "Copilot starts working in the background. I can assign tasks to Copilot from anywhere—GitHub.com, VS Code, CLI, or even mobile."

---

### PART 2: Agent HQ / Mission Control (30 seconds)

**[Navigate to Agent HQ]**

> "While working across multiple repositories and tasks, I've delegated many tasks to Copilot. Now I can see all my agent sessions—ongoing and completed—in a single mission control view."

**[Show the list of sessions]**

> "I can also create new tasks from right here using Custom Agents that I created, or partner-built agents. These are domain experts that extend Copilot across your tools and workflows."

---

### PART 3: Steer an In-Progress Session (30 seconds)

**[Open the in-progress search feature session]**

> "Let's dive into the session I just kicked off. I can see Copilot's progress on the left as it works through my task, with the draft PR on the right.
>
> As a developer, I'm in control—I can steer an ongoing session midway to have Copilot work in a different direction."

**[Add steering prompt: "Also add a 'Sort by Price' dropdown next to the search bar"]**

> "This will take a few minutes, so I'll let Copilot continue. Meanwhile, here's another session for the same feature I kicked off earlier."

---

### PART 4: Completed Session + Screenshots (30 seconds)

**[Open completed search feature session]**

> "Hey look—there's screenshots! Thanks to the Playwright MCP, Copilot can actually see what it's building."

**[Show the screenshots of the search bar working]**

> "I can look at the files it changed on the PR and ask it to make changes if needed."

**[Show Copilot Chat with model selector]**

> "I can also switch to Copilot Chat from here. Copilot gives me a choice of models from different providers—and I can even bring in my own models from Microsoft Foundry."

---

### PART 5: Agentic Code Review (30 seconds)

**[Open a PR with Code Review comments]**

> "Speaking of PRs, I created one earlier to implement a product detail page. Copilot has reviewed it and generated comments."

**[Show review comments]**

> "Look at this one about potential performance issues with large product lists, or this one addressing accessibility for the search input.
>
> This is the new agentic Copilot Code Review—combining LLM detections, tool calling, and deterministic scans for smarter reviews.
>
> I can even ask Copilot to implement all suggestions in a single PR, which kicks off another agentic task."

---

### PART 6: Security - Microsoft Defender + Autofix (30 seconds)

**[Navigate to Security tab]**

> "Security is critical. With the integration between Microsoft Defender for Cloud and GitHub Advanced Security, I can filter for runtime risk issues identified by Defender."

**[Show security alerts]**

> "A campaign to address these alerts was created. I can select all of these and assign them to Copilot Autofix, which kicks off an agentic task to fix all alerts in a single PR."

**[Assign to Autofix]**

---

### PART 7: VS Code Agent Mode + Mission Control (30 seconds)

**[Switch to VS Code]**

> "While those agents work in the background, I'll write some code myself. I can open the search feature PR directly in VS Code and continue iterating."

**[Open Copilot Agent Mode in VS Code]**

> "I'll use Agent Mode to ask Copilot to add a 'Clear Filters' button—using my model from Foundry."

**[Show Agent Sessions panel]**

> "Just like on GitHub.com, I have a mission control view in VS Code showing all my agent sessions—local agent mode, cloud agents, and CLI sessions."

---

### PART 8: Plan Agent + Custom Skills (45 seconds)

**[Open Plan Mode in VS Code]**

> "Now here's where it gets interesting. The marketing team wants the storefront to update automatically for each season—new hero banners, new featured products, new visuals.
>
> With the Plan agent, I can ask Copilot to generate a plan for this feature."

**[Show a pre-created plan for seasonal updates]**

> "Here's a plan I created earlier. But instead of just implementing this manually, we've already built custom Copilot skills using the Copilot SDK."

**[Show `.github/skills/` folder]**

> "Four specialized skills:
> - **seasonal-changes** - generates hero images and updates products
> - **calendar** - monitors marketing team's calendar for seasonal reminders  
> - **email** - reads marketing requests
> - **product-image-generator** - creates product images with Azure OpenAI"

---

### PART 9: Copilot CLI + Seasonal Update (45 seconds)

**[Open terminal]**

> "I can hand this off to Copilot CLI to run in the background. Let me trigger a seasonal update—marketing wants to switch to Summer."

**[Run command]**
```bash
python .github/skills/seasonal-changes/agent.py "Summer 2026"
```

> "Watch what happens—Copilot is:
> 1. Selecting the summer accent color—warm orange
> 2. Choosing summer products—tees, shorts, running shoes
> 3. Generating a new hero banner with Azure OpenAI
> 4. Regenerating product images with matching colors
> 5. Updating the config and saving a version backup"

**[Show it running briefly, then switch to pre-completed result]**

> "This uses custom prompts that enforce Zava's brand guidelines—no humans in images, consistent colors, always the 'Go Ahead' tagline."

---

### PART 10: Final Result + Closing (30 seconds)

**[Refresh localhost:3000 to show Summer storefront]**

> "And here's the result! Summer collection with warm orange accents, new hero banner, summer products featured—all AI-generated and brand-consistent."

**[Show versions folder]**

> "The skill automatically saves versions, so we can roll back anytime."

> "In the past few minutes, we:
> - Kicked off tasks from GitHub's Agents Panel
> - Steered agents mid-session
> - Got AI-powered code review
> - Fixed security issues with Autofix
> - Used custom Copilot SDK skills for seasonal updates
> - Triggered AI image generation from the CLI
>
> All with a unified mission control view across GitHub.com, VS Code, and CLI. That's AgentHQ—and that's the power of extending it with your own custom skills."

**[Show final summer storefront]**

---

## Feature Checklist

| Feature | Section | ✓ |
|---------|---------|---|
| Agents Panel - kick off task | Part 1 | ☐ |
| Agent HQ - all sessions | Part 2 | ☐ |
| Steer in-progress session | Part 3 | ☐ |
| Multiple versions of same task | Part 4 | ☐ |
| Playwright MCP screenshots | Part 4 | ☐ |
| Copilot Chat + model selector | Part 4 | ☐ |
| Microsoft Foundry models | Part 4, 7 | ☐ |
| Agentic Code Review | Part 5 | ☐ |
| Microsoft Defender alerts | Part 6 | ☐ |
| Copilot Autofix | Part 6 | ☐ |
| VS Code Agent Mode | Part 7 | ☐ |
| VS Code Mission Control | Part 7 | ☐ |
| Plan Agent | Part 8 | ☐ |
| Custom Skills (Copilot SDK) | Part 8 | ☐ |
| Copilot CLI | Part 9 | ☐ |
| AI Image Generation | Part 9 | ☐ |
| Version backups | Part 10 | ☐ |

---

## Timing Breakdown

| Section | Time | Cumulative |
|---------|------|------------|
| Intro | 20s | 0:20 |
| Agents Panel | 30s | 0:50 |
| Agent HQ | 30s | 1:20 |
| Steer Session | 30s | 1:50 |
| Completed Session | 30s | 2:20 |
| Code Review | 30s | 2:50 |
| Security/Autofix | 30s | 3:20 |
| VS Code Agent Mode | 30s | 3:50 |
| Plan + Custom Skills | 45s | 4:35 |
| CLI + Seasonal Update | 45s | 5:20 |
| Closing | 30s | 5:50 |

**Note:** Aim for 5:00, buffer to 5:30 max. Cut security section if running long.

---

## Backup Commands

```bash
# Activate environment
source zava_copilot/bin/activate

# Run seasonal update
python .github/skills/seasonal-changes/agent.py "Summer 2026"

# Check calendar for seasonal reminders
python .github/skills/calendar/agent.py --check-seasonal 7 --auto-trigger

# Start preview server
cd zava-storefront && python -m http.server 3000

# Save version manually
cd zava-storefront && python scripts/save_version.py "Summer 2026"
```

---

## Pre-Created Assets Needed

1. **GitHub repo** with Zava storefront code
2. **Agent session (in-progress)** - search bar feature
3. **Agent session (completed)** - search bar with Playwright screenshots
4. **PR with Code Review comments** - product detail page
5. **Security alerts** from Microsoft Defender
6. **Plan document** for seasonal updates feature
7. **Pre-generated Summer 2026** images (in case generation is slow)

---

## Key Transitions

| From | To | Transition Line |
|------|-----|-----------------|
| Intro | Agents Panel | "Here's the code repo on GitHub..." |
| Agent HQ | Steer Session | "Let's dive into the session I just kicked off..." |
| Steer | Completed | "This will take a few minutes...here's another session I kicked off earlier" |
| Completed | Code Review | "Speaking of PRs, I created one earlier..." |
| Code Review | Security | "Security is critical..." |
| Security | VS Code | "While those agents work in the background..." |
| VS Code | Plan/Skills | "Now here's where it gets interesting..." |
| Plan | CLI | "I can hand this off to Copilot CLI..." |
| CLI | Closing | "And here's the result!" |
