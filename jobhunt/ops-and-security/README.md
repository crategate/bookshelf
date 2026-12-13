---
book: jobhunt
chapter: ops-and-security
audience: private
imported_from: zcode memory store jobhunt-bef113cfcf9999ff
imported_on: 2026-12-11
---

# ops and security

Scanning, incident triage, PII audits, key handling.

Imported on 2026-12-11. Facts are as of the dates stated inside each piece.

## Pieces

- [detection-tooling-notes](detection-tooling-notes.md): How to test YARA and Sigma rules on Kev's machine without installing anything, and the pySigma 2.x and yara-python details that cost round trips on 2026-12-09
- [git-history-rewrite-method](git-history-rewrite-method.md): How the 2026-12-10 rewrite of all crategate repos was done with git-filter-repo, including dirty working copies, and the traps that only showed up on throwaway copies
- [github-pii-audit](github-pii-audit.md): 2026-12-10 audit of Kev's GitHub account crategate for personal data and secrets, then the history rewrite that stripped his personal email from every repo, all...
- [obsidian-plaintext-api-keys](obsidian-plaintext-api-keys.md): Two Obsidian NYSEH notes hold live plaintext API keys and keypair bytes; Kev was advised to rotate; unconfirmed as of 2026-10-25
- [scan-verification-protocol](scan-verification-protocol.md): Scan verification rules set 2026-11-04 after ghost-row day, webReader tool UNTRUSTED (cached, hijacked, injected content), live means posting page clean via plain...
- [security-incident-triage--part-01](security-incident-triage--part-01.md): On 2026-12-02 Kev clicked a phishing link (fake Microsoft support, sent via an abused SendGrid click tracker on cbc.ca, redirecting to...
- [security-incident-triage--part-02](security-incident-triage--part-02.md): Cache format on this Brave build, worked out 2026-12-08 during the Percolator check ([[percolator-trade-status]]), so it does not have to be...
