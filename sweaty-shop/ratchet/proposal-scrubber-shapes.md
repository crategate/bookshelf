---
name: proposal-scrubber-shapes
description: base58, base64, and mnemonics are shapes the scrubber does not know. Use when a unit touches keys or moves a state off the machine.
status: proposed
filed: 2026-12-12
by: zcode session, at the boss's brief
---

# Shapes the Scrubber Does Not Know

## The judgment it replaces

None. A guard is missing.

## The count

Found on 2026-12-12 by reading `scrub.rs` against its doc. The scrubber knows provider key prefixes, private key blocks, raw byte arrays, signed tokens, credential shaped assignments, and hex runs of forty or more.

It does not know these.

| Shape | Why it matters here |
| --- | --- |
| base58, 85 to 90 characters | A Solana keypair is exactly that |
| base64, a bare blob | How most wallets export one |
| A 12 or 24 word mnemonic | The seed everything else comes from |

A key in one of those shapes passes, unless it is in the key file. Those are refused by value now.

## The replacement

Two patterns in `scrub.rs`, as `Finding::Key`.

- A run of 85 to 90 characters from the base58 alphabet, inside word bounds.
- Eighty six base64 characters followed by `==`, which is one 64 byte value.

A mnemonic needs a word list and has false positives, so it waits.

## The risk

A long identifier, or a hex digest with no zero in it, reads as a key and the tool that showed it refuses. For a Solana shop that is the right way to be wrong. Vex should make the call.

## The price

An hour, with a test for each shape and one for each false positive.
