# LinkedIn Conversation Assistant

By Orly Vlot · v0.1.2 · Independent, open-source skill

Prepare and track relevant personal messages and finite A/B campaigns while preserving conversation context and preventing accidental repeat sends.

## Try it

> Use $linkedin-conversation-assistant for 20 new eligible contacts from my Sheet, with my approved A/B texts and no automatic follow-ups.

## Example outcome

From a synthetic six-contact Sheet, two contacts have prior sends, one has opted out and one lacks required ownership evidence. The assistant prepares two personalized A/B messages, excludes the others and claims zero sends until execution is proven.

## Install

[Download this skill](https://github.com/OrlyVlotConsultancy/linkedin-workflow-skills/raw/main/downloads/linkedin-conversation-assistant.zip). Unzip and place the `linkedin-conversation-assistant` folder in your agent's supported skills directory. For Codex this is `~/.codex/skills/`. For ChatGPT use skill upload where available; availability varies by account. Review the files before installing. [Full instructions](https://github.com/OrlyVlotConsultancy/linkedin-workflow-skills#installation).

## What you need

Your own Google Drive/Sheets connection for the private administration. For agent execution, an authorized browser/integration with the necessary capabilities; otherwise the skill prepares work for manual execution. No Sales Navigator or access to the creator's systems. Python/openpyxl is optional for generating an import template.

## How it works

The skill creates or reuses the versioned eight-tab private workbook, processes its own task, and preserves status/evidence for resuming. Each downloadable package is standalone and interoperable with the other three. [Read the instructions](SKILL.md).

## Execution and limitations

Manual preparation is the initial mode. Explicit agent execution requires suitable tools and the user's actual instruction. LinkedIn prohibits third-party website automation; this skill does not provide platform permission, scrape protection or a safe sending quota. Do not use it to bypass restrictions. Sheet coordination is not an atomic exactly-once system. No live LinkedIn actions were used to validate this public release.

[Privacy](https://github.com/OrlyVlotConsultancy/linkedin-workflow-skills/blob/main/PRIVACY.md) · [Terms](https://github.com/OrlyVlotConsultancy/linkedin-workflow-skills/blob/main/TERMS.md) · [Support](https://github.com/OrlyVlotConsultancy/linkedin-workflow-skills/issues) · [License](https://github.com/OrlyVlotConsultancy/linkedin-workflow-skills/blob/main/LICENSE)

LinkedIn is a trademark of its owner. This project is not affiliated with or endorsed by LinkedIn, Google or OpenAI.
