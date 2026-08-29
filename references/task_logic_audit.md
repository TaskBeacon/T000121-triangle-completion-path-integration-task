# Task Logic Audit

## 1. Paradigm Intent

- Task: Triangle Completion / Path Integration Task.
- Primary construct: integration of self-motion and landmark cues during homing.
- Manipulated factors: homing cue condition (`self_motion`, `landmark`, `combined`, `conflict`); for conflict trials, landmark rotation direction (left/right 15 degrees); four counterbalanced outbound layouts with small target jitter.
- Dependent measures: selected homing endpoint, Euclidean endpoint error, heading error, response time, timeout rate, and relative proximity to the self-motion-defined versus landmark-defined home locations in conflict trials.
- Key citations: Kessler et al. (2024), Figure 1 and Supplementary Figure 1/Table 1; Nardini et al. (2008); Zhao and Warren (2015); Chen et al. (2017).
- Adaptation boundary: the cited experiments used real walking or HMD/VR. This implementation is a standard-monitor, pointer-controlled two-dimensional virtual-environment adaptation. It preserves the three-goal outbound sequence, cue manipulations, 20-second delay, 15-degree conflict rotation, balanced conditions, and endpoint-error analysis, but does not claim vestibular equivalence to physical walking.

## 2. Block/Trial Workflow

### Block Structure

- Total blocks: 1 test block.
- Trials per block: 40 (10 per cue condition), following the Chen et al. parameter column in Kessler et al. Supplementary Table 1.
- Randomization/counterbalancing: a deterministic participant-seeded plan balances the four cue conditions, four outbound layouts, and the two conflict rotation directions; trial order is shuffled within the single block.
- Condition weight policy: balanced custom trial specifications; `task.condition_weights` is `null` because scheduling is performed by the documented custom generator.
- Condition generation method: custom `generate_trial_specs(...)` in `src/utils.py`.
- Why labels alone are insufficient: each scheduled trial must jointly bind cue condition, outbound geometry, target jitter, landmark rotation direction, and the true/landmark-defined home endpoints before `run_trial()` starts.
- Generated condition shape: immutable `NavigationTrial` records passed directly into `run_trial()`.
- Runtime-generated trial values: none of the core experimental factors are sampled inside `run_trial.py`; all geometry and rotations are precomputed from the participant seed.

### Trial State Machine

1. `outbound_goal_1`
   - Onset trigger: `outbound_goal_1_onset`.
   - Stimuli shown: virtual field boundary, three stable red-star landmarks, current-position marker, and the first visible goal.
   - Valid response: pointer click on the visible goal.
   - Timeout: record outbound timeout and continue to the next goal to keep the scheduled trial auditable.
   - Next state: `outbound_goal_2`.
2. `outbound_goal_2`
   - Onset trigger: `outbound_goal_2_onset`.
   - Stimuli shown: same environment, current marker at goal 1, next sequential goal.
   - Valid response: pointer click on goal 2.
   - Timeout: record and continue.
   - Next state: `outbound_goal_3`.
3. `outbound_goal_3`
   - Onset trigger: `outbound_goal_3_onset`.
   - Stimuli shown: same environment, current marker at goal 2, final goal.
   - Valid response: pointer click on goal 3.
   - Timeout: record and continue.
   - Next state: `cue_delay`.
4. `cue_delay`
   - Onset trigger: `cue_delay_onset`.
   - Stimuli shown: the environment is hidden; a fixation marker is shown. In `landmark` trials, a neutral rotation symbol indicates the desktop analogue of the cited disorientation manipulation without revealing an internal condition label.
   - Valid keys: none.
   - Duration: 20 seconds in human mode; QA/simulation profiles shorten wall-clock execution while preserving the nominal value in task factors.
   - Next state: `homing_response`.
5. `homing_response`
   - Onset trigger: condition-specific homing trigger.
   - Stimuli shown: virtual field and final-position marker. Landmarks are absent for `self_motion`, veridical for `landmark` and `combined`, and rotated 15 degrees left/right around the final position for `conflict`.
   - Valid response: one pointer selection from an invisible, exhaustive endpoint grid overlaying the field.
   - Timeout: no endpoint; error metrics remain null and trial is marked `timeout`.
   - Next state: `response_ack` when a response exists, otherwise `inter_trial_interval`.
6. `response_ack`
   - Onset trigger: `homing_selected` emitted by the selection primitive.
   - Stimuli shown: the selected endpoint only, without correctness feedback.
   - Duration: 0.25 seconds (inferred usability adaptation).
   - Next state: `inter_trial_interval`.
7. `inter_trial_interval`
   - Stimuli shown: fixation.
   - Duration: 0.5 seconds (inferred).
   - Next state: next scheduled trial or completion screen.

## 3. Condition Semantics

- `self_motion`: landmarks disappear for homing; the participant must rely on the remembered outbound route and current position.
- `landmark`: the delay includes disorientation and landmarks reappear veridically; landmark information supports reorientation while self-motion information is degraded.
- `combined`: veridical landmarks and self-motion route information are both available.
- `conflict`: self-motion information remains available, but the landmark configuration is covertly rotated 15 degrees left or right around the final outbound position.
- Participant-facing text source: static instructions and prompts are defined in `config/*.yaml`; spatial scenes are generated from cited geometry by `src/utils.py` using PsyFlow/StimBank primitives.
- Auditability: every scene builder receives the complete precomputed `NavigationTrial`; no raw condition token is displayed.
- Localization: all participant wording is config-defined Chinese text using `SimHei`; scene geometry is language-independent.

## 4. Response and Scoring Rules

- Response mapping: pointer click on each outbound goal; one pointer click in the virtual field for the remembered first goal during homing.
- Response source: pointer target maps supplied to `StimUnit.capture_pointer_sequence(...)`.
- Missing-response policy: record timeout; do not impute an endpoint.
- Correctness logic: this is a continuous-error task, not a binary accuracy task. Endpoint error is Euclidean distance between selected and true home positions; heading error is the angular difference between the final-to-selected and final-to-home vectors.
- Conflict scoring: compute the landmark-defined home by rotating the true home 15 degrees around the final position, then compute response proximity to the two cue-defined endpoints.
- Reward/penalty: none; no correctness feedback is shown.
- Running metrics: valid endpoints, mean endpoint error, mean absolute heading error, and timeouts.

## 5. Stimulus Layout Plan

- Screen: outbound goal screens.
  - Stimulus IDs: `field_boundary`, `landmark_star`, `current_marker`, `goal_marker`, `outbound_prompt`.
  - Layout: a 6.9 x 8.8 m virtual field scaled into a centered 483 x 616 px arena; prompt at `[0, 350]`; all spatial primitives share one world-to-screen transform.
  - Size/spacing: landmarks use 34 px stars; goals use 18 px circles; current marker uses 12 px; prompt height 25 px and does not overlap the arena.
  - Check: arena leaves horizontal margins and 50 px between prompt and its top edge at 1280 x 800.
- Screen: homing response.
  - Stimulus IDs: `field_boundary`, condition-appropriate landmarks, `current_marker`, `homing_prompt`, invisible `response_cell` targets.
  - Layout: same arena and transform as outbound screens. A 13 x 17 invisible grid covers the field without gaps; grid targets have zero opacity and are not participant-facing.
  - Check: landmarks remain within the arena after 15-degree rotation; prompt remains above the arena; no target marker reveals the true home.
- Screen: response acknowledgement.
  - Stimulus IDs: arena, condition-appropriate landmarks, current marker, `selected_marker`.
  - Layout: selected marker is overlaid at the clicked cell center; no true-home marker appears.

## 6. Trigger Plan

- `experiment_start`: 1; `instruction`: 2; `block_start`: 10.
- `outbound_goal_1_onset`: 20; `outbound_goal_2_onset`: 21; `outbound_goal_3_onset`: 22.
- `outbound_selection`: 30; `outbound_complete`: 31; `outbound_timeout`: 32.
- `cue_delay_onset`: 40.
- `homing_self_motion`: 50; `homing_landmark`: 51; `homing_combined`: 52; `homing_conflict`: 53.
- `homing_selected`: 60; `homing_complete`: 61; `homing_timeout`: 62.
- `block_end`: 90; `experiment_end`: 99.

## 7. Architecture Decisions (Auditability)

- `main.py`: one mode-aware flow for config/runtime setup, participant-seeded trial-plan generation, one block, summary, and shutdown.
- `utils.py`: yes; it owns deterministic balanced trial specifications, world/screen geometry, scene construction, endpoint-grid construction, rotations, and pure analysis helpers that PsyFlow does not provide.
- Custom controller: no.
- Custom generator: yes, for the pre-bound geometry/condition factors listed above.
- Legacy/backward compatibility: none.
- Framework ownership: PsyFlow owns trial identity, pointer hit testing, timing, triggers, responder injection, phase logging, and persistence. `run_trial.py` only sequences source-defined phases and reads their recorded states.

## 8. Inference Log

- Decision: standard-monitor two-dimensional pointer environment instead of HMD walking.
  - Why: the TaskBeacon desktop/web profiles cannot assume a tracked room-scale HMD.
  - Rationale: the cited work defines endpoint distributions and cue manipulations as the core analysis; geometry and cue semantics are preserved while hardware equivalence is explicitly disclaimed.
- Decision: response endpoint is discretized to a 0.5 m invisible grid.
  - Why: PsyFlow's public pointer-sequence primitive provides audited target selection but not unrestricted click capture.
  - Rationale: 0.5 m resolution is substantially smaller than the cited 2.15 m homing distance and supports continuous-like endpoint-error analysis without task-local event loops.
- Decision: 30-second homing and 15-second per-goal response guards.
  - Why: the cited papers do not provide desktop response deadlines.
  - Rationale: generous guards prevent speed pressure from changing the navigation construct.
- Decision: 0.25-second selection acknowledgement and 0.5-second inter-trial interval.
  - Why: not specified in the source.
  - Rationale: brief non-evaluative acknowledgement prevents accidental double input; the interval separates trials.
- Decision: visual rotation symbol and viewpoint transform stand in for physical disorientation.
  - Why: physical turning cannot be enforced in a standard-monitor task.
  - Rationale: the symbol and transformed view degrade route-based orientation while landmarks remain available for reorientation, matching the condition's functional purpose.
