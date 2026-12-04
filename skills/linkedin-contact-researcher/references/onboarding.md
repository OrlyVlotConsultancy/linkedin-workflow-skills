# First-use setup: help the user connect their tools

Do not assume the user has connected Google Drive, enabled browser control,
installed a browser extension, granted file-write access or signed in to LinkedIn.
Installing this skill does none of these things. Use this guide before the first
task and whenever access changes. Reuse working connections and completed setup.

## Start with a brief readiness check

Discover the host's actual tools and their schemas. Check the requested workflow,
Drive/Sheets read-and-write capabilities, and browser availability only where the
task needs it. Say what already works and the next missing step in plain language.
Help with one missing dependency at a time; do not dump a technical checklist or
require browser setup for work that can use supplied text and manual preparation.
Keep the user's original scope and authorization while helping with setup.

## Connect the user's Google Drive and Sheets

1. If no suitable connection exists, use the host's connection-discovery or
   connection-setup tools when available. Otherwise, guide the user through the
   host's current Plugins, Apps, Connections or integrations settings, finding
   Google Drive/Sheets and choosing Connect. Verify the real current labels in
   the host UI or its official help; never invent a button, tool or settings URL.
2. Explain why access is needed: create and maintain a private Sheet in the user's
   own Drive. The skill does not need the publisher's account or private systems.
   Let the user choose the intended Google account and complete Google's sign-in,
   consent and any required verification in the supported secure flow. Never ask
   for passwords, tokens, cookies or recovery codes in chat, and never broaden
   permissions silently. Apply the host's approval requirements at that step.
3. If several connected accounts could fit and the intended one is unclear, ask
   which to use. Check the chosen account and available creation/update tools;
   a connection that can only search or read is not proof of Sheet write access.
   Help resolve the actual missing write permission using supported settings.
4. After the user finishes, rediscover the tools and continue workbook.md. Verify
   the real native Sheet, private access, headers and saved settings by readback.
   If access remains unavailable, explain the exact missing capability and offer
   an import template or drafts as preparation only. Do not claim a Drive Sheet
   exists, collect live personal records in an unverified destination or perform
   LinkedIn actions without the required durable administration.

## Enable a supported browser when needed

If the task needs live LinkedIn access and no browser control is available, help
the user enable the browser/computer-use connection supported by their host. Use
an available setup tool or current official instructions. If the host requires
an extension or pairing step, guide the user to the official supported extension
and let them complete the required installation, permissions and pairing.
Do not assume Chrome, a specific menu path, a paid plan or a particular extension.
Verify that an actual browser/tab is available after setup; saying it was enabled
is not confirmation. Do not substitute hidden endpoints or session credentials.

If this host cannot provide browser control, say so and keep helping: use supplied
profile/post/conversation text and exports for research/drafts, then provide exact
links and text for manual actions. Do not imply that changing a toggle can grant
a capability the host does not support. Browser access is separate from permission
to execute external actions; retain the user's chosen manual/agent mode.

## Help with LinkedIn sign-in

Open ordinary LinkedIn in the selected authorized browser session when needed.
If signed out, explain the next visible login step and hand control to the user
through the host's supported takeover flow when available. Let them enter their
credentials and complete MFA, passkeys or security checks in the secure browser.
Never request secrets in chat or bypass a challenge. If takeover is unsupported,
give short instructions for signing in directly in that session and ask them to
return when done. Do not continue browser work while user control is pending.

When control returns, verify the current visible session and the acting account
from its existing account menu or supplied identity; do not visit the user's own
profile solely to check this. Confirm the account matches the workbook. A security
challenge or account restriction is a platform stop, not an ordinary missing
connection to work around. Never change accounts to evade a restriction.

## Resume the task

Resume at the saved selection/checkpoint after verifying the missing dependency.
Do not restart the campaign or request duplicate authorization for unchanged work.
If a verified workbook exists, record setup gaps and the resume point in Runs.
If none exists yet, give a concise handoff without pretending it was logged.
Distinguish connected, browser-enabled, signed-in, prepared and externally executed
states. No invitation, message, like or comment is sent merely to test setup.
