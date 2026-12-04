---
name: linkedin-contact-researcher
description: "Verify identity, connection evidence and task-relevant professional facts for selected LinkedIn contacts, then populate a private Google Sheet. Use for bounded contact research, not invitations, messages or feed actions."
---

# LinkedIn Contact Researcher

Version 0.1.3. Build an evidence-based professional contact list without confusing a job title with ownership or treating unknown facts as false.

Start with [connection and sign-in setup](references/onboarding.md) before the first task or when access is missing. Do not assume Drive, browser control or LinkedIn sign-in is ready; help the user complete the missing setup.

Read [workbook setup and journal](references/workbook.md) before the first Sheet operation, and [execution boundaries](references/operating.md) before LinkedIn interaction. Create or reuse the user's private Google Sheet; the workbook is the administration, not a LinkedIn API.

## Inputs and research questions

Use an explicit contact selection or accepted connections from the workbook.
Confirm the business question: profession, organizational role, ownership,
market, services or public business contact route. Reuse existing current
evidence before browsing. Do not rebuild everyone's profile on every run.
For a broad list, classify first and deepen only the relevant contacts or
material uncertainties. Keep occupation independent of business ownership and
commercial fit; do not import the publisher's private cluster taxonomy.

## Research and record

1. Initialize/reuse the workbook and confirm each observed canonical profile URL.
   A name/company match alone cannot merge identities. Preserve source dates and
   historic connection evidence; acceptance date is unknown unless proven.
2. Prefer user-provided profile text/export and existing Research rows. Ordinary
   profile access is only for a specifically selected missing research question,
   within actual host access and platform limits. Do not scrape a member list or
   expand into unrelated profiles. A login wall is not proof a person is absent.
3. Read the official organization website for role/ownership/services when it
   answers the question. Public business Instagram/other sources are optional
   and question-driven, not mandatory per person. Do not infer private facts.
4. Append one claim per fact to Research, with literal supporting excerpt, real
   source URL, checked time, outcome and organization binding. Use found,
   not_found after a sufficient bounded check, unresolved for conflicting or
   inaccessible evidence, and not_researched for questions not attempted.
5. Update only the corresponding reviewed Contacts projection. Mark classified,
   partial, review or complete to match the assigned questions, not field count.
   Conflicting ownership remains unresolved; occupation does not establish it.
6. Summarize coverage and the precise missing questions. One local identity review
   must not stop unrelated contacts. Research never grants outreach permission.

No invitations, messages, replies, follows or feed actions. Do not store sensitive
personal biography or infer health, beliefs or protected characteristics. No
automatic transition to Network Builder or Conversation Assistant.
