---
name: token-efficient-agent-context
description: Kev wants project agent context kept light through a small root
  AGENTS.md index plus on-demand topic docs, because the AFHO project suffered
  from context bloat
metadata:
  node_type: memory
  type: feedback
  originSessionId: sess_e42813e4-f76b-4e2a-b805-ffe5289823ed
---

On 2026-12-01, while initializing plotter, Kev asked for "lightweight agents files in dedicated folder" and for research into a token-efficient project setup, saying "The AFHO project i think suffered because i didn't know about keeping the context light with modularized agents and so forth."

**Why:** In his view, long always-loaded instruction files and monolithic modules made earlier sessions on AFHO slow and expensive.

**How to apply:** On any project for him, keep the always-loaded root AGENTS.md to commands, invariants, and an index, and put detail in single-topic docs (plotter uses `.agents/`) that are read only when the task touches that area. Keep source files small enough that an edit reads one to three files. Read the section relevant to the task rather than whole files where possible. My interpretation: this is a standing preference across his projects, not a one-off for plotter. Related: [[plotter-project-goals]].
