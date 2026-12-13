---
name: security-incident-triage--part-01
description: On 2026-12-02 Kev clicked a phishing link (fake Microsoft support, sent via an abused SendGrid click tracker...
metadata: node_type: memory type: project originSessionId: sess_98c345db-7b14-4a95-8049-20788bcc12a8
part_of: security-incident-triage
part: 1 of 2
---
On 2026-12-02 Kev clicked a phishing link (fake Microsoft support, sent via an abused SendGrid click tracker on cbc.ca, redirecting to accounts-msft[.]com) in Brave. He asked for a threat assessment and said: "You can access my Brave cache, wallet plugins, whatever needed to access the threat."

Environment facts (as of 2026-12-02):
- Debian 13 on Asahi Linux, arm64 (Apple Silicon). Brave profile at `~/.config/BraveSoftware/Brave-Browser/Default`, HTTP and code cache at `~/.cache/BraveSoftware/Brave-Browser/Default`. Cookies DB is `Default/Cookies` (no `Network/` subdir).
- Extensions in the Default profile: Backpack, Jupiter Wallet, Bitwarden (manifest name is a msg placeholder, id nngceckbapebfimnlniiiahkandclblb), Vimium. Wallets share the profile with Gmail and general browsing.
- ProtonVPN app runs (Free tier, US-FREE server, WireGuard). A direct IPv6 socket outside the tunnel was seen, but `ip -6 route` shows the `pvpn-killswitch-ipv6` dummy route active, so it was most likely a socket opened before the VPN connected, not a live leak. Suggested options were connect VPN before opening the browser, or `nmcli connection modify SETUP-1780 ipv6.method disabled`. Not confirmed done.
- Also uses Debian's `firefox-esr` (profile `~/.mozilla/firefox/falij1fv.default-esr`). Google Chrome is installed too (`/opt/google`).
- Patch drift root cause, found 2026-12-02: last `apt upgrade` ran 2026-10-18 and `unattended-upgrades` is not installed, so Brave (1.97.59 to 1.100.59) and firefox-esr (153.5.0esr to 153.8.0esr) were both behind. Brave's apt source, pins, and holds are all fine, no reinstall needed, 143 packages were pending with 0 kept back.
- Hardening advice given 2026-12-02. `apt upgrade` DID run on 2026-12-04 at 20:18, so Brave 1.100.62 and firefox-esr 153.8.0esr are current as of 12-08. Still unconfirmed: unattended-upgrades plus the Brave origin pattern, ufw is active and enabled as of 2026-12-09 (rules not readable without sudo, nothing listens from outside except mDNS), wallets in a separate browser profile, uBlock Origin and HTTPS-Only in Firefox, DoH, passkeys on Gmail and GitHub.
- Firefox profile `falij1fv.default-esr` add-ons as of 2026-12-08: Phantom 25.16.0, MetaMask 13.57.0, Bitwarden, uBlock Origin, React Developer Tools, User-Agent Switcher and Manager, Vimium. So Firefox is not a clean browser either, any live test of a suspect site needs its own profile.
- Lesson Kev raised: he reads the agent's thinking notes, so apparent surprises there (like a version gap) should be explained rather than left dangling.

Outcome: not compromised. Brave showed a "Security error" interstitial, zero cache or JS entries from the final domain, no cookies, no downloads, no persistence changes. Verdict was Low, click and email metadata leaked only.

**Why:** Wallets and plaintext keys (see [[obsidian-plaintext-api-keys]]) make browser incidents high stakes, and Kev wants forensics rather than guesses.

**How to apply:** For any future "did I get pwned" question, go straight to on-disk forensics without asking again for permission, read-only: History sqlite copy, `Cache/Cache_Data` entries by mtime window (the key URL and response headers including Location are readable as strings), `Code Cache/js` by mtime, `Sessions/Tabs_*` for tab titles, Cookies by host and creation time, Downloads table, extension mtimes. Open follow-ups to recheck if a new incident comes up: Brave version, IPv6 leak, whether wallets were moved to a separate profile (suggested, not done). Never print cookie values or the Gmail address in reports beyond what is needed.
