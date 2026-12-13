---
name: env-edits-go-in-real-dotenv
description: Config changes belong in the real buyer/.env (hidden, rsynced to the VPS), not only in .env.example
metadata:
  node_type: memory
  type: feedback
  originSessionId: sess_a9b1249c-ca3f-4fed-ad55-b61eb2b40b9e
---

When changing buyer configuration, apply values to the actual `buyer/.env` — it exists locally as a hidden dotfile and is what rsyncs to the VPS. Updating only `.env.example` drew a direct correction: "ok change it in the actual .env — why would you put this in example env."

**Why:** the real `.env` is the source of truth that ships with each VPS sync; example files never execute. Also: a plain `ls` missing dotfiles once led to wrongly assuming the real `.env` lived only on the VPS.

**How to apply:** after any config-knob change, edit `buyer/.env` directly (preserving secrets and per-launch values like `BASE_MINT`); use `.env.example` only to document knobs for fresh setups. Check for hidden dotfiles before concluding a config file is absent.

Related: [[buyer-devnet-test-status]]
