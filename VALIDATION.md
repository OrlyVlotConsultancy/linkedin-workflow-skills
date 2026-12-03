# Validation evidence — 3 December 2026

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

- Creation and readback of a real private native Google Sheet.
- ChatGPT plugin packaging, publication review and actual public installation links.

## Public release readback

The repository is PUBLIC with main as its default branch. Each of the four skill
pages returned HTTP 200 without authentication. All four ZIPs were downloaded
without credentials and their SHA-256 hashes matched downloads/sha256.json.
Reproduce this check with `python tools/verify_public.py`.

No live LinkedIn invitations, messages, likes or comments were performed for this release. No claim is made that LinkedIn allows browser automation. Instruction tests and workbook tests do not establish atomic concurrency or exactly-once execution.
