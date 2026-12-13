---
name: zcode-import
description: Turn one explicitly selected zcode rollout into a scrubbed, searchable, resumable Shop shift. Use when migrating old conversational work.
metadata:
  type: howto
  verified: 2026-12-12
---

# zcode Import

Select the rollout yourself, then run:

```sh
sweatshop memory import-zcode --rollout /path/to/rollout.jsonl
```

The importer reads only that file. It accepts user and assistant text records, skips other record types, counts corrupt lines, and creates a normal shift under the current project. It never scans hidden session databases or bulk-imports every past session.

Imported text passes known-secret redaction and credential-shape scrubbing before it reaches `events.jsonl`. `zcode-import.json` records schema version, source file name, SHA-256 hash, imported turn count, and corrupt-line count. The source hash supports provenance checks without copying the raw rollout into the shelf.

The command rolls the new shift immediately. Continue with `sweatshop memory resume --shift <id>`, filtered `memory search`, or the generated journal and current project state.

The importer preserves conversational text, not arbitrary zcode tool semantics. Use the original rollout when a task needs evidence outside the imported user and assistant records.

`_tools/import_zcode_memories.py` remains the compatibility importer for zcode's separate memory-store files. It serves a different input format.
