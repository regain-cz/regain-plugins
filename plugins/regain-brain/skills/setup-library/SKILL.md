---
name: setup-library
description: Help set up a new Regain Brain library, propose its first schema and taxonomy, and save the agreed design. Use when someone asks how to structure a new library, choose note types or tags, or initialize its SCHEMA.md.
---

# Set up a Regain Brain library

## Ask about intended use

Use the details the user already gave. Ask the missing questions together, usually no more than three:

- What should this library help you do or answer, and who will use or maintain it?
- What kinds of material will you save? One or two representative examples are enough.
- How will people find things again? Ask for a few typical questions or filters.

Resolve the intended library with `list_libraries` when the user names it or wants to save. If names match more than one permitted library, ask which workspace or library they mean. If it has yet to be created, draft the design and point the user to the Regain Brain web app to create a hosted library. A proposal can proceed from the answers without a connection. To save when the connector is disconnected, use the `connect` skill.

## Propose the first schema

Show a concise draft for the root `SCHEMA.md` in the user's language. Use UTF-8 Markdown with LF line endings and start with `# ` followed by a title. Include:

- **Purpose and boundaries** specifying its audience, what belongs there, and what should stay elsewhere.
- **Note types** grounded in the materials the user expects to save. Define a minimal set of required fields and any optional fields. Show one short, fictional example that follows the proposed format. For hosted notes, put any metadata below the opening H1 heading.
- **Taxonomy** defining a small set of initial topics or tags and when to apply them. Include a rule for choosing between close categories and adding a new term. Tie the choices to the user's typical retrieval questions.
- **Maintenance** specifying how to name notes, capture provenance where relevant, and mark outdated or superseded guidance if that matters for this library.

Use only as much structure as the examples and queries justify. Treat scope, fields and taxonomy as conventions for contributors and assistants. Label assumptions for the user to correct. Ask whether they want to adjust the proposal or save the displayed version in the named library. A request to save an already agreed design is enough to proceed. A request for ideas alone stops at the proposal.

## Publish the agreed schema

1. Recheck the named destination with `list_libraries` immediately before submitting. Require `storage: hosted`, `status: ready`, `revision: null`, and `permissions.edit: true`. Verify that `list_sources` returns an empty list. A failed or denied read does not establish emptiness. For an existing library, offer to review the existing schema under the ordinary save workflow. For GitHub-backed storage, leave the draft in the conversation for the repository's own schema workflow. If write access is missing, keep the draft and explain the required consent and library permission.
2. Use `publish_changes` with the resolved `libraryId`, a fresh `operationId`, `expectedRevision: null`, a short one-line message, and one change for `SCHEMA.md` with `preimage: null` and the agreed Markdown as `content`. Keep examples fictional. Do not copy material from other libraries, create sample notes, or change permissions. A revision or path conflict ends initialization. Recheck the library and explain what changed before any further proposal.
3. Use `read_operation` with the returned ID. Report library, path and revision after `published` or `complete`. While still queued or retrying, report pending and provide the operation ID. Use the existing save-knowledge recovery workflow and retain the operation ID for the identical proposal if a retry is needed.
