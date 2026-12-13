---
name: verify-and-privacy
description: Verify generated memory and audit its privacy boundaries. Use before trusting a rebuild or importing external history.
metadata:
  type: howto
  verified: 2026-12-12
---

# Verify and Privacy

```sh
sweatshop memory verify
```

Verification rebuilds each digest from raw events, compares the saved schema and content, checks resume size and source pointers, and scans bookshelf map links. A missing or stale digest is a failure. Corrupt event lines remain visible in the digest count.

A map finding names its README path. Classify that path before assigning the failure to a memory change; the scan covers the whole configured shelf.

## Rebuild checks

- Run `memory roll --shift <id>` twice and compare hashes.
- Resume in a fresh process and follow a cited digest or event range.
- Exercise search with project, date, kind, and shift filters.
- Run the workspace tests for redaction, schema defaults, corrupt logs, path confinement, token caps, unit context, and tool-result pairing.
- Run `git diff --check` and the bookshelf publisher checks after documentation changes.

## Privacy

Known key values are redacted before generated memory is written. Credential shapes are scrubbed as a second pass. Raw shift recording uses the same protections. Jev events store scrubbed questions, outcomes, confidence, hashes, cache state, and unit kind, never raw Jev state.

Private books keep `audience: private` on generated journals and never auto-inject. Journals, current state, capsules, and candidates use `inject: never` or live outside bookshelf injection. Retrieval requires an explicit command or read.

Path confinement rejects traversal in book names, unit ids, named files, and dependency manifests. Imported rollouts and raw event logs have a 32 MiB cap. Reference files have a 256 KiB cap. Resume, current state, evidence lists, and journal boxes have separate size limits.

Scrubbing is the last line, not permission to paste secrets into prompts, logs, memory, shelf pieces, or Jev state. Known limitations of the Jev shape scrubber remain documented in `sweaty-shop/manual/jev`.
