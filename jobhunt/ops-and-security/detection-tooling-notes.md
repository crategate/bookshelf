---
name: detection-tooling-notes
description: How to test YARA and Sigma rules on Kev's machine without
  installing anything, and the pySigma 2.x and yara-python details that cost
  round trips on 2026-12-09
metadata:
  node_type: memory
  type: reference
  originSessionId: sess_8f373e04-13f7-4ec5-b0f0-16177c96a3fb
---

Kev's machine has no yara, sigma or sigma-cli, and system Python has no yaml or yara modules. Test rules in a throwaway environment instead, for example `uv run --with yara-python --with pyyaml --with "pysigma<2.4" --with pysigma-backend-splunk python -I script.py`. Nothing is installed system wide, the wheels land in `~/.cache/uv/environments-v2`, and uv uses its own managed CPython 3.14 under `~/.local/share/uv/python` (there since 2026-09-26). A working rule set and its test script live in `~/malware-evidence/percolator-2026-12-09/detections/` (validate.py, README.md), see [[percolator-trade-status]].

pySigma as of 2026-12-09 (2.3.0 and 2.4.0) differs from older docs and examples:
- `SigmaRule.from_yaml` takes rule text. A path string fails with "'str' object has no attribute 'get'". `rule.detection` is an object, so read the raw YAML for any home-made evaluation.
- Backends convert with `backend.convert(...)`, not `translate`. The Splunk class is still `SplunkBackend`.
- `pysigma-backend-microsoft365defender` 0.3.2 does not import on pySigma 2.1.2 through 2.4.0 (missing SigmaTransformationError), so no Defender KQL that way. Splunk SPL works.
- In Sigma, `1 of selection_*` uses the prefix as written, trailing underscore included. A hand-written checker that adds its own underscore finds zero members and reports every positive as a miss.
- yara-python 4.5 returns `StringMatch` objects, the name is `.identifier`, not a tuple.
- A Sigma `endswith` on a bare domain over-matches look-alike names such as notlhouo.com. Use an exact match for the apex and a dotted suffix for names under it.
- Show the unfiltered tail of a test run. A grep filter hid a crash in my own logic checker on 2026-12-09 and a stale test record got locked into the archive. The checker in validate.py understands `name`, `name and (1|all) of prefix*` and bare `(1|all) of prefix*`. Extend it before changing a condition's grammar.
- Google Trust Services and Let's Encrypt both state notBefore about an hour early. Real issuance is the SCT timestamp inside the certificate, or expiry minus 90 days for GTS where no SCT is embedded. crt.sh lagged more than a day, Cert Spotter's `/v1/issuances` endpoint worked. This OpenSSL prints `Not After :` with a space before the colon.
- In zsh, `path` and `UID` are special variable names. Assigning to `UID` fails with "failed to change user ID" and aborts the script.
- A YARA rule file matches itself, and so does any report quoting enough of its strings. Key IOC rules on script-shaped strings, run the analyst's own notes through the rules as negative controls, and exclude rule files when scanning.

**Why:** On 2026-12-09 four failed test runs were my harness and not the rules, and the first loader rule matched my own notes, which a reviewer would have caught.

**How to apply:** Reuse validate.py for the next detection task, run notes and draft write-ups through the rules before calling them clean, and state in the write-up what was not tested (no real infected machine, no clean MeshCentral agent, no KQL).
