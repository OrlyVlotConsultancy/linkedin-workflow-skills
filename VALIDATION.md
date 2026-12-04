# Validation evidence — 3 December 2026

For the subsequent version 0.1.2 Sheet, safety, privacy and low-maintenance audit,
including actual workspace readback and Journey profile icons, see [AUDIT.md](AUDIT.md)
and the reproducible package results in release-audit.json.

## Verified locally

- Four generated skill folders pass the skill-creator structure validator.
- All four standalone ZIP archives pass CRC checks and contain their own instructions, references, schema, workbook helper, agent metadata and license.
- Every archive uses the identical workbook-v1 contract.
- The blank workbook generator was executed with Python 3.13 and openpyxl 3.1.5. Readback verified eight tabs, exact headers, frozen headers, an empty contact/message/feed inventory and the default manual mode.
- Status validation includes dispatching; the generator refuses to replace an existing workbook and rejects a future unsupported schema version.
- Three automated unittest cases pass. These validate packaging and generated workbook behavior; they do not prove LinkedIn execution or Google Drive upload.
- A targeted package scan found none of the checked private campaign IDs, private database bindings, local user paths or publisher workflow API names.

## Independent behavioral review

An independent read-only agent applied the skills to four synthetic scenarios.
It correctly excluded confirmed sends, opt-outs and unknown attempts; required
live history before another send; parked an invitation when the approved note
could not be included; left an existing like untouched when repost identity and
comment coverage were incomplete; and treated a formula-looking source as text.
The review identified missing alias storage, organization-level suppression
representation and a privacy verification gap. These were corrected in the
shared schema/instructions and packages rebuilt. No external actions were used.

## Still to verify

- ChatGPT plugin packaging, publication review and actual public installation links.

## Native Google Sheets trial

A blank workbook authored using the bundled Artifact Tool was imported with
native Google Sheets conversion. Readback confirmed all eight exact tab names,
all header arrays, schema version 1, manual execution mode and frozen headers.
Drive metadata confirmed shared=false and only the creator as owner. No real
contacts or messages were included. The private file identity and raw header
readback are retained outside published files. Seven native data tables and their
dropdown column definitions were created and read back. The Actions dropdown was
opened in Google Sheets and all six expected states were visible. Visual checks
covered Settings, Actions and Research, including horizontal navigation to state.
Import locale/timezone defaults were explicitly corrected to en_US and
Europe/Amsterdam. The instructions now require explicit reconciliation.

A synthetic action retained the same ID and single row through intent,
dispatching and unknown, with a readback after every transition. No external
action was attempted. A formula-looking Research value was written as stringValue
and read back as the literal =1+1, not a formula or numeric result. This proves
storage roundtrip, not browser execution recovery or atomic concurrency.

## Public release readback

The repository is PUBLIC with main as its default branch. Each of the four skill
pages returned HTTP 200 without authentication. All four ZIPs were downloaded
without credentials and their SHA-256 hashes matched downloads/sha256.json.
Reproduce this check with `python tools/verify_public.py`.

No live LinkedIn invitations, messages, likes or comments were performed for this release. No claim is made that LinkedIn allows browser automation. Instruction tests and workbook tests do not establish atomic concurrency or exactly-once execution.

## Release 0.1.1 readback — 4 December 2026

Repeated anonymous checks confirmed all four public page titles and all four
download hashes. Privacy, terms and support URLs returned HTTP 200 with their
expected content markers. The four plugin drafts contain the actual 1254-square
PNG and both icon references resolve inside each archive. They remain unsubmitted.
See publication-evidence.json and PUBLICATION.md for the exact distribution state.
