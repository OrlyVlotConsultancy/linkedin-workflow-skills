# LinkedIn Network Builder

By Orly Vlot · v0.1.3 · Independent, open-source skill

Turn a chosen audience into an organized invitation workflow with exact notes, duplicate checks and an auditable action log.

## Try it

> Use $linkedin-network-builder to set up my Google Sheet and prepare 12 relevant connection invitations from this list, without Sales Navigator.

## Example outcome

A consultant supplies six ordinary LinkedIn URLs and an invitation note. The skill creates the Sheet, identifies two already-connected people from provided evidence and prepares four invitations. In manual mode none is counted as sent.

## Install

[Download this skill](https://github.com/OrlyVlotConsultancy/linkedin-workflow-skills/raw/main/downloads/linkedin-network-builder.zip). Unzip and place the `linkedin-network-builder` folder in your agent's supported skills directory. For Codex this is `~/.codex/skills/`. For ChatGPT use skill upload where available; availability varies by account. Review the files before installing. [Full instructions](https://github.com/OrlyVlotConsultancy/linkedin-workflow-skills#installation).

## What you need

Your own Google Drive/Sheets connection for the private administration. For agent execution, an authorized browser/integration with the necessary capabilities; otherwise the skill prepares work for manual execution. No Sales Navigator or access to the creator's systems. Python/openpyxl is optional for generating an import template.

## How it works

The skill creates or reuses the versioned eight-tab private workbook, processes its own task, and preserves status/evidence for resuming. Each downloadable package is standalone and interoperable with the other three. [Read the instructions](SKILL.md).

## Execution and limitations

Manual preparation is the initial mode. Explicit agent execution requires suitable tools and the user's actual instruction. LinkedIn prohibits third-party website automation; this skill does not provide platform permission, scrape protection or a safe sending quota. Do not use it to bypass restrictions. Sheet coordination is not an atomic exactly-once system. No live LinkedIn actions were used to validate this public release.

[Privacy](https://github.com/OrlyVlotConsultancy/linkedin-workflow-skills/blob/main/PRIVACY.md) · [Terms](https://github.com/OrlyVlotConsultancy/linkedin-workflow-skills/blob/main/TERMS.md) · [Support](https://github.com/OrlyVlotConsultancy/linkedin-workflow-skills/issues) · [License](https://github.com/OrlyVlotConsultancy/linkedin-workflow-skills/blob/main/LICENSE)

LinkedIn is a trademark of its owner. This project is not affiliated with or endorsed by LinkedIn, Google or OpenAI.
