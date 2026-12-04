# Ordinary LinkedIn: execution and boundaries

No Sales Navigator subscription, /sales/ URL, Navigator list, private CRM or
publisher backend is required. Work with ordinary profile URLs,
company pages, public websites, user-provided exports/text and Messaging/feed.
Tools remain the user's own authenticated tools; a skill adds no permissions.

Read `onboarding.md` for first-use setup. Check whether browser tools are actually
enabled and whether the selected session is signed in. If not, help the user
enable the supported browser connection and complete sign-in before proceeding.

LinkedIn prohibits third-party browser automation and scraping. Read the current
policy before live agent execution and explain the practical account risk without
claiming a safe rate. Default to preparing work for human execution. When the user
explicitly requests agent execution, preserve their requested scope and use only
the host's authorized tools and confirmation rules; record actual capabilities and
limitations. Do not represent availability of a browser as LinkedIn permission.
Do not automate website interaction when the user has chosen manual operation.
Do not use hidden endpoints, cookies, stealth, anti-detection delays or CAPTCHA
bypass. A platform restriction, verification challenge or safety notice stops
LinkedIn activity; do not switch accounts/routes to continue around it.

Confirm the acting account from supplied account identity or existing visible
account UI. Never visit its profile solely for this check. On login walls, hand
control to the user using the host's takeover API when supported. Resume after
they return control and verify the actual state. Do not ask for secrets in chat.

One browser controller. Use only visible content and documented UI operations.
Reuse a healthy tab and bounded views, preserve a forward cursor, avoid full
profile inventories or opening each feed post in a separate tab. Use canonical
post IDs only from actual rendered URLs, not guesses. If no stable identity can
be observed, skip that target rather than enabling a duplicate action.

Runtime permissions and host safety rules override these instructions. Honor the
user's requested count or stopping boundary. Do not turn a technical page size
into a quota or consent request. When no scope is given, clarify a useful scope
before starting external actions. Continue independent preparation if a tool is
temporarily unavailable. State the actual blocker and checkpoint; do not label
tool trouble as a LinkedIn restriction without platform evidence.

Official policy: https://www.linkedin.com/help/linkedin/answer/a1341543

## Portable and low-maintenance operation

Discover current tool schemas and permissions on first use and after a capability
change. Inspect current visible UI labels, recipient identity, note limits and
confirmation behavior; never hardcode selectors, page sizes, sending quotas or
product-plan assumptions. Recheck platform policy before a new live session,
reuse that session's result, and refresh after a material notice or access change.
Use the current user's own purpose, tone, offer, audience and interests. There is
no default company positioning, sector taxonomy, approved campaign, contact list
or business account. Never derive such inputs from the publisher's branding.
Preserve schema-v1 compatibility and additive user columns. Stop on unsupported
future versions rather than silently resetting the workbook. Optional Python
helpers are templates, not a required hosted service. No scheduled maintenance,
publisher credentials, private database, pinned browser version or dated campaign
is needed to use these skills.
