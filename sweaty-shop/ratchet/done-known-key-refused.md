---
name: done-known-key-refused
description: A Jev state that holds one of the loaded keys is refused before it is cached, scrubbed, or sent. Use when a path sends text off the machine.
status: done
done_on: 2026-12-12
---

# A Loaded Key Never Reaches Jev

## The judgment it replaces

None. This one closes a hole.

## The count

Found on 2026-12-12 while writing the guide to the scrubber. The doc said base58, base64, and mnemonic shapes were caught. The code had none of the three, and nothing on the Jev path checked for the boss's own keys by value.

## What changed

`JevClient::ask` refuses a state that holds a loaded key, before anything else. The client carries the loaded keys for that one check. Two tests hold it, and one of them uses a shape no pattern knows.

## The risk

A key in a shape the patterns miss that is not in the key file. That is still open. [proposal-scrubber-shapes](proposal-scrubber-shapes.md)
