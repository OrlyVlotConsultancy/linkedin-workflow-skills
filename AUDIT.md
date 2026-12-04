# Portability and safety audit — version 0.1.2

## First-use guidance added in version 0.1.3

All four packages now include references/onboarding.md and link to it from their
main instructions before the first task or when access is missing. The guide
checks actual tool capabilities, helps connect the user's Google Drive/Sheets,
resolves the intended Google account and write access, guides supported browser
setup and LinkedIn sign-in, and verifies access after the user finishes. It does
not assume existing connections, request secrets in chat, invent host settings,
test setup by sending messages or bypass challenges. Unsupported browser hosts
retain manual preparation, and missing Sheet access is reported honestly.

The saved guide and main entry point were reopened and read back for all four
existing workspace skills. Release scans verify the guide is present and
identical across all four standalone ZIPs. This checks instructions and package
integration; it is not an end-to-end OAuth/onboarding test across every host.

Checked 4 December 2026. All four public skills and their existing workspace
copies were reviewed and updated. Existing workspace identities, permissions,
workflow scope and profile selections were preserved.

## Google Sheets: creation and actual administration

The earlier native creation/import test verified a real private Google Sheet,
all eight exact header arrays, schema version, native tables and dropdowns.
The current audit rechecked owner-only access. Synthetic records were written
to Contacts, Research, Campaigns, Messages and Feed, with four workflow Runs
checkpoints. Every written field was read back from the same native Sheet and
matched; a literal =1+1 remained a string. No member was contacted or researched.
Private readback evidence is retained outside published files.

The shared instructions now explicitly prohibit declaring setup complete from
a local template or plan. All four must return the actual native Sheet URL,
verify access/headers, persist their own workflow rows and read back stable IDs,
text, statuses and checkpoints. Storage failure prevents external actions.
Optional local Python code generates an import template; it cannot authenticate
to Drive or replace the host's actual creation/import connector.

## LinkedIn safety

Preserved controls: acting-account and canonical-target identity; exact approved
text; person/organization suppression; connected/pending and prior-send checks;
one controller/operator; durable intent and dispatch readback before activation;
target-bound positive confirmation; no blind retry after an unknown outcome;
no duplicate like/comment; no automatic workflow expansion or follow-ups;
platform-stop enforcement; no hidden endpoints, cookies, bypass or stealth.
The audit also made the private feed rule explicit: an executed comment upgrades
a confirmed/existing main like; an unknown like cannot be bypassed by commenting.

These are equivalent behavioral principles, not an identical private security
implementation. The publisher's private server tickets, cryptographic bindings
and transactional controls are not included. Google Sheets coordination is not
an atomic lock or an exactly-once system. Do not run parallel writers.
No live LinkedIn execution was tested or represented as platform-approved.

## Company knowledge and data

All runtime instructions, schemas, helpers and ZIP contents were checked for
private campaign IDs, personal contacts, business domains, source-document IDs,
publisher service routes, account URLs, credentials and local user paths. No
such data was found in the release scan. References to the publisher's previous
offer and named backend providers were generalized during this audit.

Intentional public attribution remains: author name, repository/license/support
links and the requested Journey visual identity. These are not a company
dossier or business inputs. The skills require the current user's own purpose,
audience, tone, offer, interests, account and authorization.

## Evergreen operation

No dated offers, baked-in target lists, sector taxonomy, stable UI selectors,
claimed sending quotas or premium-plan assumptions are required. Runtime tools
and current visible limits are discovered when needed. Platform policy is
checked per new live session or material notice. Schema-v1 migration is additive;
unknown future versions stop rather than reset. There is no publisher API,
hosted database or scheduled maintenance service.

Low maintenance does not mean maintenance-free: host capabilities, LinkedIn UI
or policy, and Google connector behavior may change. The instructions preserve
manual preparation and honest capability/error reporting when that happens.

## Workspace readback and branding

After saving, all four existing workspace skills were reopened and their full
editor contents read through the visible UI. Version 0.1.2, Sheet readback rules,
journal footer, unknown protection, portable-operation rules and existing host
policy were present. Journey icons use navy #0B1C48, red #D32F2F, an ivory tile
and the existing pin geometry, with distinct workflow symbols. The four icons
were visually verified on the reloaded profile showcase. No private Site or
original Link1/2/3/4 skill was changed.
