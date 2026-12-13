---
name: confirm-target-before-building
description: Kev's process correction — restate ambiguous UI/feature requests
  and confirm the exact target component before implementing
metadata:
  node_type: memory
  type: feedback
  originSessionId: sess_62b03666-1cce-44b6-9dbf-70d4c07e81cb
---

On 2026-11-06, mid-animation-feature work, Kev said: "Verify you know wtf i
am requesting before you burn through an entire quota's worth of tokens." I
had implemented alternating slide-ins on the wrong component (the
possible-pulls strip) after two ambiguous descriptions ("tier views", "the
main view. Selecting each tier of pack"); his actual target was the
Just-pulled feed rows.

**Why:** Kev is quota-conscious and describes UI in loose language; a
wrong-target build wastes far more than a short confirmation costs. In the
same session two different "lists of cards" were pointed at, one session
apart.

**How to apply:** when a UI/animation request names components loosely,
write a compact restatement of the target component and behavior (flagging
any one-line ambiguity like direction) and get a confirm before writing
code. Related: [[remix-not-clone-setup-first]], [[powerpacks-interview-project]].

Interpretation note (2026-11-07): when Kev quantifies a feel tweak with a
concrete parenthetical — "increase playback speed by 100% (make it 1s if
it's set to 0.5s rn)" — the concrete number is the real target, not the
multiplier, and his assumed current value may be wrong (actual duration
was 240ms). Measure the code first, aim at his stated number.

Interpretation note (2026-11-08): confirm-first applies to LOOSE specs.
When Kev hands over a fully choreographed one — the silver-tier glare was
specced as exact group counts, directions, speeds, and settle behavior,
ending "I'll leave you to try a v1 and we'll go from here" — build v1
autonomously through the whole request; re-asking burns the very quota
this rule protects.

Post-delivery note (2026-11-10): confirming the target is half the rule;
the other half is mapping the delivery back. After the rip/sell-flow
build (one spec spanning Packs, /reveal, and Collection screens), Kev
tested on his own :8081 instance, tapped Buy, hit the reveal directly,
and asked "what other parts of the prompt did you completely eliminate?"
— the confirm modal and hold button were live one screen away (Collection
→ Sell This Slab, where his prompt put them). When one spec lands across
multiple screens, ship the summary WITH a prompt→feature map plus the
exact click-path to each piece: he tests immediately, on his own server,
and reads anything he can't instantly find as cut work.
