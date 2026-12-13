---
name: application-form-troubleshooting
description: Job form shows a generic submit error, match the exact on-screen text to the handler before blaming a rate limit, never POST-probe the submit endpoint, Percolator join form failing with "Failed to submit application" since 12-06
metadata:
  node_type: memory
  type: project
  originSessionId: sess_08ba9e00-7f4d-42b9-838f-a3b502b9e793
---

When an application form shows a submit error, read the page's script chunks first (curl the chunk, grep the error string, read the handler) and match the EXACT text Kev quotes against what each code path prints before naming a cause. Never send POST probes to the submit endpoint, not even empty bodies.

**Why:** two mistakes on 2026-12-06 on percolator.trade/join. First, two empty POSTs went to /api/applications to read the error, and their limiter is "max 3 applications per hour" (my reading, keyed on IP), so probes and every click of submit may spend Kev's allowance. Second, I attributed his red message to that 429 when the rate-limit path prints "Rate limited, max 3 applications per hour" on the page. He was actually reading "Failed to submit application", which is either the server's generic failure or the form's fallback for a non-Error throw. Kev pushed back ("if its ip limited why does vpn not resolve it, their page is broken") and he was right. The 429 was only a side effect of his retries.

**How to apply:** GET or OPTIONS is fine for route checks. A 429 on a probe does not prove the 429 is what the user sees. Ruled out on 12-06 with read-only checks: VPN (Proton on proton0 was really carrying traffic), site reachability, and his 8 Brave extensions (none alter requests, site code does not wrap fetch). Other doors from their report-bug page: x.com/PercolatorTrade, discord.gg/fJa4BDBxPN, t.me/+fFHf5lGRAbk4OGEx. No application folder or tracker row for Percolator yet. Related, [[portal-submission-mechanics]].

Resolved 2026-12-08 (Kev confirmed the status is 500 and it failed on Windows too). The client prints the server's own error string, and the server route on the public repo returns 500 with "Failed to submit application" from one catch-all around the database insert. Cause is server-side and no client change can fix it. Resolved the same night: the project's production database and backend had been deleted, detail in [[percolator-trade-status]]. The step that settled it in one ping was the site's own `/api/health` plus a DNS lookup of the backend hostnames the bundle names, so for any persistent unexplained failure, check whether the service behind the form is even alive before reading more code.

Lesson that generalises: when a form keeps failing across browsers or machines and the on-screen text is a generic string, look for the company's public repo and read the route source before any more client-side tries. That took minutes and settled in one read what two days of retries and a rate-limit theory had not. Switching OS or browser is never worth trying when the page shows the handler's own error message.
