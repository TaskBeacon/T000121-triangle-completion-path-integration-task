# Parameter Mapping

## Mapping Table

| Parameter ID | Config Path | Implemented Value | Source Paper ID | Evidence (quote/figure/table) | Decision Type | Notes |
|---|---|---|---|---|---|---|
| `cue_conditions` | `task.conditions` | `self_motion`, `landmark`, `combined`, `conflict` | `NC2024_KESSLER` | Figure 1c identifies the four internal/external cue manipulations. | `direct` | Participant screens never display these internal tokens. |
| `total_trials` | `task.total_trials` | `40` | `CHEN2017` | Kessler et al. Supplementary Table 1: 10 trials per condition, 40 total. | `direct` | QA/simulation profiles shorten counts only. |
| `environment_size` | `task.environment_size_m` | `[6.9, 8.8]` m | `CHEN2017` | Kessler et al. Supplementary Table 1, Chen et al. column. | `direct` | Mapped to a 483 x 616 px arena at 70 px/m. |
| `landmark_count` | `task.landmark_positions_m` | `3` landmarks | `CHEN2017` | Supplementary Figure 1 and Table 1 define the rich environment with three landmarks. | `direct` | Abstract vector beacons replace HMD landmark meshes. |
| `target_visibility` | `task.outbound_layouts` and stage sequencing | sequential | `CHEN2017` | Supplementary Table 1: target visibility at start was sequential. | `direct` | One goal is visible in each outbound stage. |
| `target_jitter` | `task.target_jitter_m` | `±0.4` m | `CHEN2017` | Supplementary Table 1: target jitter ±0.4 m. | `direct` | Applied deterministically to home and second-goal positions. |
| `homing_distance` | `task.outbound_layouts` | approximately `2.15` m | `CHEN2017` | Supplementary Table 1: homing distance 2.15 m. | `adapted` | Four layouts range around the cited distance after jitter. |
| `waiting_time` | `timing.waiting_time_s` | `20.0` s | `CHEN2017` | Supplementary Table 1: waiting time 20 seconds in all conditions. | `direct` | QA/simulation scale wall-clock time but retain the nominal parameter. |
| `conflict_rotation` | `task.conflict_rotation_deg` | `±15°` | `NC2024_KESSLER` | Supplementary Table 1 reports 15° left/right in Nardini and Chen; Figure 1c defines covert landmark rotation. | `direct` | Sign alternates within conflict trials. |
| `disorientation_speed` | `cue_delay` desktop analogue | source target `~90°/s` | `CHEN2017` | Supplementary Table 1: disorientation turning speed approximately 90°/s. | `adapted` | Desktop implementation uses a visual orientation-change cue rather than enforcing body rotation. |
| `response_grid` | `task.response_grid_columns/rows` | `14 x 18` | `NC2024_KESSLER` | Endpoint location is the core response variable in Figure 1c/d. | `inferred` | Public pointer-selection primitives require discrete hit areas; cells exhaustively cover the arena at roughly 0.49 m resolution. |
| `outbound_deadline` | `timing.outbound_goal_deadline_s` | `15.0` s | `NC2024_KESSLER` | No desktop click deadline is specified. | `inferred` | Generous guard prevents speed pressure. |
| `homing_deadline` | `timing.homing_deadline_s` | `30.0` s | `NC2024_KESSLER` | No desktop click deadline is specified. | `inferred` | Missing responses are recorded as timeouts. |
| `selection_ack` | `timing.selection_ack_s` | `0.25` s | `NC2024_KESSLER` | Not specified. | `inferred` | Non-evaluative acknowledgement only. |
| `inter_trial_interval` | `timing.inter_trial_interval_s` | `0.5` s | `NC2024_KESSLER` | Not specified. | `inferred` | Separates trials without conveying correctness. |

