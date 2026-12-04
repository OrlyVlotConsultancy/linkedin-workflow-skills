---
name: linkedin-conversation-assistant
description: "Prepare or execute authorized personal LinkedIn messages and campaign variants through Messaging, with context, exclusions and exact-text registration in a private Google Sheet. Use for messages and replies, not profile research or invitations."
---

# LinkedIn Conversation Assistant

Version 0.1.3. Prepare and track relevant personal messages and finite A/B campaigns while preserving conversation context and preventing accidental repeat sends.

Start with [connection and sign-in setup](references/onboarding.md) before the first task or when access is missing. Do not assume Drive, browser control or LinkedIn sign-in is ready; help the user complete the missing setup.

Read [workbook setup and journal](references/workbook.md) before the first Sheet operation, and [execution boundaries](references/operating.md) before LinkedIn interaction. Create or reuse the user's private Google Sheet; the workbook is the administration, not a LinkedIn API.

## Campaign or individual conversation

Use the user's actual purpose, audience, tone, offer, approved wording and count.
Support a single personal message, context-specific reply or a finite campaign.
Never preload offers, dates, market segments or assignments not provided by the
current user. For new campaign copy, draft and obtain the concrete content
decision if not already authorized. Reuse existing authorization and unchanged
texts when resuming; an internal page/batch needs no new consent.

## Bind eligibility, text and history

1. Initialize/reuse the workbook. Read Campaigns and all relevant Messages/Actions
   pages; count unique confirmed action IDs across batches. Exclude prior sends,
   unknown attempts, opt-outs, ongoing conversations needing separate treatment,
   known purchases and duplicate organizations where the campaign requires it.
2. Reuse Contacts/Research classifications. Do not visit profiles or reopen full
   research. A missing material eligibility fact is a local review for Contact
   Researcher; continue with other proven suitable contacts.
3. Preserve a Campaigns row per immutable version: exact templates, variable
   definitions, audience criteria, offer sources, authorization and any real dates.
   Check material offer claims against the actual source/user briefing. Do not
   invent a launch, discount, partnership, urgency, previous meeting or experience.
4. Bind each Messages row to contact, organization, campaign version and variant.
   Keep historical variant assignments. Personalize only proven fields; use an
   approved singular/general phrasing if a practice name is absent. If that
   changes meaning or approved content, park rather than fabricate. No forced
   50/50 ratio and no second message to repair test balance.
5. Use ordinary LinkedIn Messaging only. Locate the recipient by conversation
   search and establish profile-URL identity from the conversation UI/exports,
   not name alone. Check relevant live conversation history and imported history;
   partial coverage cannot establish no earlier pitch/objection. Missing identity
   is review, not a reason to visit the profile in this workflow.
6. For manual mode, write the exact ready-to-use message and actual observed
   conversation link. For agent execution, verify exact recipient and full text,
   journal intent and dispatch, activate Send once, then verify the exact outgoing
   message in that conversation and confirm the same action row. Never send on
   Enter unless the actual editor's send behavior has been established.
7. Record incoming replies separately with direction inbound. Draft replies in
   context only when asked; campaign authorization is not automatic reply or
   follow-up authorization. Keep response, substantive reply, lead and purchase
   outcomes distinct. Report denominators and observed coverage; do not declare
   a winning variant from a tiny or unbalanced convenience sample.

One person/organization mismatch or unknown result is isolated; an account stop
stops external messaging. No profile research, invites, InMail or Sales Navigator.
