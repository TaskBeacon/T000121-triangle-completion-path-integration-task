Use case: infographic-diagram
Asset type: TaskBeacon task flow diagram
Primary request: Create a clean, publication-ready task flow diagram as a timeline collection for the behavioral task described below.

Task: Triangle Completion / Path Integration Task
Construct: path integration / visual-landmark cue integration
Rows/conditions:
- Self-motion: landmarks are absent during homing.
- Landmark: a disorientation cue is shown during the hidden interval, then veridical landmarks are visible during homing.
- Combined: no disorientation cue; veridical landmarks are visible during homing.
- Conflict ±15°: landmarks are rotated 15 degrees clockwise or counterclockwise about Goal 3 during homing.

Timeline phases for every row:
- Outbound (`15 s max each`): one tall teal arena, three orange landmarks near its upper edge, a blue-ring start/current position, and three yellow goals connected by a thin triangular route. Label the route exactly `Goal 1 → Goal 2 → Goal 3`.
- Hidden (`20 s`): dark empty screen with centered `+`; for the Landmark row only, use a centered circular arrow and label `Disorient`.
- Homing (`30 s max`): the same tall arena viewed from Goal 3, with a blue current-position ring and prompt `Return to Goal 1`; hide all yellow goals and the route. Self-motion has no orange landmarks. Landmark and Combined have the original three orange landmarks. Conflict has the orange landmark array rotated and a small precise arc labeled `±15°`.
- Selected (`250 ms`): same homing scene with one small white endpoint dot; label `No feedback` and do not show the true Goal-1 position.

Visual requirements:
- White background, landscape orientation, crisp dark text, restrained row accent colors.
- Four horizontal rows, exactly one per condition, with condition labels at left.
- Four participant-screen snapshots per row connected by thin black arrows.
- Use identical snapshot size and a consistent tall arena aspect ratio in all arena panels.
- Gray participant-screen boxes, subtle row separators, even spacing, compact timing labels below panels.
- Make all text legible at normal document preview size.
- Leave a clean blank header band across the top 15-18% of the image for a fixed title, subtitle, and TaskBeacon logo added after generation.

Accuracy constraints:
- Do not invent phases, stimuli, keys, rewards, scores, or timings.
- Do not add people, headsets, lab equipment, rooms, decorative scenes, logos, watermarks, or branding.
- Do not draw the task title, construct subtitle, any logo, brand mark, or `TaskBeacon` text in the generated image.
- Draw only the four-row timeline below the blank header band.
- Preserve these exact terms: `Self-motion`, `Landmark`, `Combined`, `Conflict ±15°`, `Outbound`, `Hidden`, `Homing`, `Selected`, `Goal 1 → Goal 2 → Goal 3`, `Return to Goal 1`, `Disorient`, `No feedback`, `15 s max each`, `20 s`, `30 s max`, `250 ms`, `±15°`.
- Show three landmarks, not two or four.
- During homing never show the route or any yellow goal.
- Show no landmarks in Self-motion homing; show veridical landmarks in Landmark and Combined homing; show rotated landmarks only in Conflict homing.

Style:
TaskBeacon scientific infographic style: clean vector-like raster image, organized spacing, simplified top-down arena diagrams, restrained color accents, and a blank header-safe area.
