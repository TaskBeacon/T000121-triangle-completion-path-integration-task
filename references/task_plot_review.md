# Task Plot Review

## Round 1

- Evidence match: four conditions, phase order, timings, landmark availability, and no-feedback selection were present.
- Failed item: the generated timeline began inside the fixed header region, so the post-processed title and subtitle overlapped the column labels.
- Action: regenerated with a 23% empty header-safe band and all timeline content below it.

## Round 2

- Header spacing and overall readability passed.
- Failed items: Self-motion outbound omitted the three source landmarks; the outbound timing lost `each`; Conflict landmarks became bars and lacked an explicit rotation arc.
- Action: edited only those semantic details while preserving the layout.

## Round 3

- Outbound landmarks, `15 s max each`, and circular conflict landmarks with `±15°` passed.
- Failed item: Selected panels with landmark cues showed only two orange landmarks because the white endpoint replaced the central landmark.
- Action: requested a surgical restoration of the full three-landmark arrays.

## Round 4

- Failed item persisted: the endpoint still occupied the central landmark position in the three landmark-present Selected panels.
- Action: explicitly moved the white endpoint to the lower-left and required three independently countable orange landmarks.

## Round 5 — Pass

- Four condition rows are present and correctly labeled: Self-motion, Landmark, Combined, and Conflict ±15°.
- Phase order and timings are legible: Outbound (`15 s max each`) → Hidden (`20 s`) → Homing (`30 s max`) → Selected (`250 ms`).
- Every outbound panel shows a triangular three-goal route and three orange landmarks.
- Self-motion homing has no landmarks; Landmark and Combined have three veridical landmarks; Conflict has three rotated landmarks with a `±15°` arc.
- Each landmark-present Selected panel retains all three landmarks and adds a distinct white endpoint without revealing Goal 1.
- No correctness feedback, yellow homing goal, homing route, participant, device, room, generated brand mark, or unsupported stimulus appears.
- Arena ratios and screen-panel scales are consistent; labels do not overlap.
- The fixed centered title, centered construct subtitle, and top-right TaskBeacon lockup are present without overlap.

Final decision: PASS after five generation rounds.
