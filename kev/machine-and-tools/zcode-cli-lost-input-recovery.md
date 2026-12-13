---
name: zcode-cli-lost-input-recovery
description: /compact eats trailing prompt text; where ZCode CLI stores
  transcripts/input queue locally and how to recover or avoid losing a message
metadata:
  node_type: memory
  type: reference
  originSessionId: sess_f6bf4875-1320-41ec-88c2-a175531479e8
---

On 2026-09-18 kev lost a giant prompt by sending it together with `/compact` — the trailing text was dropped client-side: it never appeared in input_history, any model request, or the summarizer prompt (the stored compact payload was literally `{"text": "/compact"}`, 8 chars, NO instructions field at all). `/compact`'s "additional instructions" slot did NOT receive it — the client discards trailing text at submission time (silent data loss in command-with-args parsing; reportable bug). Note: even when the instructions slot works as designed, it only biases what the summary keeps — it never executes work — so task prompts belong in normal messages regardless. Forensic caveat: the summarizer boilerplate line "There may be additional summarization instructions provided in the included context" appears in EVERY compaction request; its presence does not mean any instructions were attached.

Local forensics map (verified 2026-09-18):
- `/home/kev/.zcode/cli/rollout/model-io-sess_*.jsonl` — every model call, one JSON line each; scan `request.messages` for role=user to see what actually reached the model; `querySource` marks main_turn / compact / session_title.
- `/home/kev/.zcode/cli/db/db.sqlite` (open with `file:…?mode=ro` URI) — `input_history` table has every submitted or steered prompt; `session_input` table is the queue with status (promoted / admitted / cancelled), delivery, and full payloads; `kind='compact'` rows show exactly what the compact command carried.
- `/home/kev/.zcode/cli/log/zcode-YYYY-MM-DD.jsonl` — CLI log.
- Messages typed while the agent is mid-turn land in `session_input` (delivery=queue) and are delivered the following turn — check there before assuming a follow-up was lost.

Guidance for kev (he regularly sends very long multi-part prompts, see [[user-kev-sol-launcher]]): run `/compact` by itself first, then paste the long prompt as a normal message — post-compact is actually the best moment for a giant prompt since context was just freed. **Recovery that WORKED (2026-09-18): Ctrl+Z in the TUI text prompt** — the composer's undo history survives the command submission that wiped the text; kev got the entire lost prompt back this way ("sheeeesh"), so undo is the FIRST thing to try, before db forensics. Other places to look if undo fails: input_history / session_input in db.sqlite, then the rollout tail; also terminal scrollback or clipboard manager since the client may drop text before persisting it anywhere.
