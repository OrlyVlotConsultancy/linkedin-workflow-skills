---
name: linkedin-network-builder
description: "Plan and execute a user-authorized LinkedIn connection selection using ordinary LinkedIn and a private Google Sheet. Use for invitations and their registration, not research, messages or feed engagement."
---

# LinkedIn Network Builder

Version 0.1.3. Turn a chosen audience into an organized invitation workflow with exact notes, duplicate checks and an auditable action log.

Start with [connection and sign-in setup](references/onboarding.md) before the first task or when access is missing. Do not assume Drive, browser control or LinkedIn sign-in is ready; help the user complete the missing setup.

Read [workbook setup and journal](references/workbook.md) before the first Sheet operation, and [execution boundaries](references/operating.md) before LinkedIn interaction. Create or reuse the user's private Google Sheet; the workbook is the administration, not a LinkedIn API.

## Inputs and selection

Use the user's audience, supplied selection/company pages, invitation wording,
account and requested count. Capture these in Runs.scope_json. If starting from
an association, list the most relevant named contacts across associations first
before exhausting one organization, unless the user chooses another order.
Use ordinary company employee links/search or supplied URLs. A title in a list
can support selection, not a full research or ownership conclusion. Do not visit
profiles for research during this workflow. Hand a missing material fact to
Contact Researcher with the relevant URL and question.

## Execute the selection

1. Initialize/reuse the workbook. Populate Contacts from observed professional
   names/URLs; preserve existing IDs, suppression and action history.
2. Check connected/pending indicators, previous confirmed/unknown invitation
   actions and person/organization exclusions. Never reinvite a pending or
   already connected person; do not infer acceptance from a sent invitation.
3. Use the approved invitation template and observed first name. Include a note
   only when the user's account actually offers it. Inspect the current character
   limit; do not assume premium note features. If the note cannot be used, park
   that invitation for a user decision rather than silently sending without it.
4. In manual mode, supply the direct ordinary LinkedIn link and exact note with
   status ready. In authorized agent mode, journal intent, inspect the recipient
   and composer, journal dispatch, activate once and confirm pending status on
   the same person. Record evidence using the workbook protocol.
5. Update connection_state to pending only with evidence. Count invitations,
   connected skips, pending skips, reviews and unknown outcomes separately.

Do not send DMs, follow accounts, withdraw invitations, like/comment or begin
another workflow automatically. A visible invitation limit stops this activity;
never claim that an ordinary-account note limit is a general account ban.
