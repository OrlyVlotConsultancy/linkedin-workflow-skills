# LinkedIn Workflow Skills

Four open-source agent skills by **Orly Vlot** for ordinary LinkedIn accounts,
with a private Google Sheet in the user's own Drive. Version 0.1.2.

| Skill | What it helps you do | Download |
| --- | --- | --- |
| [LinkedIn Network Builder](skills/linkedin-network-builder) | Turn a chosen audience into an organized invitation workflow with exact notes, duplicate checks and an auditable action log. | [ZIP](downloads/linkedin-network-builder.zip) |
| [LinkedIn Contact Researcher](skills/linkedin-contact-researcher) | Build an evidence-based professional contact list without confusing a job title with ownership or treating unknown facts as false. | [ZIP](downloads/linkedin-contact-researcher.zip) |
| [LinkedIn Conversation Assistant](skills/linkedin-conversation-assistant) | Prepare and track relevant personal messages and finite A/B campaigns while preserving conversation context and preventing accidental repeat sends. | [ZIP](downloads/linkedin-conversation-assistant.zip) |
| [LinkedIn Feed Assistant](skills/linkedin-feed-assistant) | Make professional feed engagement deliberate, with relevant likes and specific comments instead of generic praise or engagement bait. | [ZIP](downloads/linkedin-feed-assistant.zip) |

## What this demonstrates

Reusable agent workflows with a shared data contract, task boundaries,
evidence-based research, exact personal messages and recoverable action logging.
The public packages are newly generalized from private working practices; they
contain no private campaign, CRM records, transcripts or credentials.

## Installation

1. Open a skill page, inspect `SKILL.md` and download its ZIP.
2. Install its unzipped folder in your agent's skill directory. For Codex, use
   `~/.codex/skills/<skill-name>/`. In ChatGPT, upload the skill through Skills
   where your account/workspace supports this. Other agents must support
   SKILL.md-style instructions or you can use the instructions manually.
3. Connect **your own** Google Drive/Sheets tools. Ask the skill to create your
   private `LinkedIn Workspace` Sheet. Keep that verified URL for all four skills.
4. Set your audience, account, scope and wording. Start with manual preparation;
   request agent execution explicitly only when your tools and permissions allow.

Each skill works independently. Installing all four does not start four jobs.
Use one operator per workbook/account. They share the same eight tabs: Settings,
Contacts, Research, Campaigns, Messages, Feed, Actions and Runs.

## Capability matrix

| Capability | Supported behavior |
| --- | --- |
| Drive administration | Create/reuse native private Google Sheets using the user's connector |
| Workbook fallback | Generate a blank .xlsx for import; a local file is not a Drive upload |
| Invitations | Exact note/target preparation, optional requested agent execution and evidence |
| Research | Selected professional facts from supplied text/exports and relevant official sites |
| Messages | Context, suppression and duplicate checks; exact text/variant binding; Messaging only |
| Feed | Relevant likes and selective specific comments, with per-post action states |
| Recovery | Stable action IDs, durable dispatch intent, no blind retry after uncertainty |
| Out of scope | Sales Navigator, stealth/scraping infrastructure, unlimited outreach, publisher CRM |

## Important execution limitation

LinkedIn prohibits third-party tools that scrape or automate its website. These
skills do not grant LinkedIn permission or guarantee account safety. Manual work
and preparation remain available without browser automation. Actual agent
execution depends on the user's tools, host rules and authorization. A platform
restriction stops LinkedIn actions. [LinkedIn's policy](https://www.linkedin.com/help/linkedin/answer/a1341543).

## ChatGPT distribution

The four standalone skills have also been uploaded to the creator's ChatGPT
workspace and featured on its workspace profile. Workspace members can access
those copies; external users should use the four public GitHub downloads.
Official directory publication is not part of this delivery.

Downloadable skills are the public portable delivery. ChatGPT skills availability
and sharing depend on the account/workspace. A private plugin upload or an
unreviewed package is **not** a public directory listing. OpenAI is retiring
custom GPTs; these are not four newly published GPT Store GPTs.
[Skills documentation](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
and [GPT publication changes](https://help.openai.com/en/articles/8798878-sharing-and-publishing-gpts).

## Build and verification

`python build.py` regenerates the four skills from public source and builds
standalone ZIPs. `python -m unittest discover -s tests -v` checks workbook,
package behavior using synthetic cases. Journal decisions receive a separate
behavioral review. The optional workbook
generator needs `openpyxl`; runtime agents can use native Sheets tools instead.
See [validation evidence](VALIDATION.md) for what was actually tested.

## Contact and reuse

MIT licensed. [Report an issue](https://github.com/OrlyVlotConsultancy/linkedin-workflow-skills/issues). [Privacy](PRIVACY.md).
[Terms](TERMS.md). Author: Orly Vlot. Not affiliated with LinkedIn, Google or OpenAI.
