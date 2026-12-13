---
name: no-research-subagents
description: Kev banned background research subagents on 2026-11-29 after they
  burned tokens and died on usage limits
metadata:
  node_type: memory
  type: feedback
  originSessionId: sess_3fe580e1-8ed1-4498-b575-970415bdf3cd
---

Kev explicitly banned launching research or general-purpose subagents ("STOP USING FUCKING SUBAGENTS. PUT IN GLOBAL CONFIG. it never works. it just burns tokens for nothing.") on 2026-11-29. Two rounds of parallel web-research agents were killed by provider usage limits mid-run, and one stalled waiting for a Bash permission prompt a background agent cannot answer.

**Why:** Background subagents in this environment stall on permission prompts and are repeatedly killed by the provider 5-hour usage limit, so long research tasks rarely complete and consume large token budgets for no deliverable.

**How to apply:** Do web research and multi-step tasks directly in the main session using WebSearch, WebFetch, and Bash. Never spawn background research agents. This rule is also recorded in the global config at ~/.zcode/AGENTS.md, see [[screener-project-vision]] for the project it originated from.
