from __future__ import annotations

from typing import Any

from psyflow import StimUnit, next_trial_id, set_trial_context

from .utils import (
    NavigationTrial,
    build_homing_visuals,
    build_outbound_scene,
    build_response_targets,
    endpoint_metrics,
    nearest_cell_id,
    world_to_screen,
)


def _set_context(
    unit: StimUnit,
    *,
    trial_id: int,
    block_id: str,
    condition_id: str,
    phase: str,
    deadline_s: float,
    valid_keys: list[str],
    factors: dict[str, Any],
    stim_id: str,
) -> None:
    set_trial_context(
        unit,
        trial_id=trial_id,
        phase=phase,
        deadline_s=deadline_s,
        valid_keys=valid_keys,
        block_id=block_id,
        condition_id=condition_id,
        task_factors={**factors, "stage": phase},
        stim_id=stim_id,
    )


def run_trial(
    win,
    kb,
    settings,
    condition,
    stim_bank,
    trigger_runtime,
    block_id=None,
    block_idx=None,
):
    if not isinstance(condition, NavigationTrial):
        raise TypeError("triangle-completion trials require NavigationTrial conditions")
    spec = condition
    trial_id = int(next_trial_id())
    block_name = str(block_id or "test")
    triggers = settings.triggers
    plan_data = spec.to_dict()
    factors = {**plan_data, "correct_cell_id": nearest_cell_id(spec.home_world, settings)}
    data: dict[str, Any] = {
        "trial_id": trial_id,
        "subject_id": settings.subject_id,
        "run_mode": settings.run_mode,
        "schedule_seed": settings.schedule_seed,
        "synthetic_fixture": settings.run_mode != "human",
        "schedule_version": 2,
        "block_id": block_name,
        "block_idx": int(block_idx or 0),
        "condition": spec.condition_id,
        **plan_data,
    }

    outbound_timeouts = 0
    for stage_index in range(3):
        goal_number = stage_index + 1
        phase = f"outbound_goal_{goal_number}"
        scene = build_outbound_scene(stim_bank, spec, stage_index, settings)
        outbound = StimUnit(phase, win, kb, runtime=trigger_runtime).add_stim(
            stim_bank.get_and_format("outbound_prompt", goal_number=goal_number),
            *scene.visuals,
        )
        stage_factors = {**factors, "target_id": scene.target_id, "goal_number": goal_number}
        _set_context(
            outbound,
            trial_id=trial_id,
            block_id=block_name,
            condition_id=spec.condition_id,
            phase=phase,
            deadline_s=float(settings.outbound_goal_deadline_s),
            valid_keys=[scene.target_id],
            factors=stage_factors,
            stim_id=f"virtual_arena+landmarks+{scene.target_id}",
        )
        outbound.capture_pointer_sequence(
            targets={scene.target_id: scene.target},
            max_selections=1,
            duration=float(settings.outbound_goal_deadline_s),
            onset_trigger=triggers.get(f"{phase}_onset"),
            selection_trigger=triggers.get("outbound_selection"),
            complete_trigger=triggers.get("outbound_complete"),
            timeout_trigger=triggers.get("outbound_timeout"),
            highlight_targets={scene.target_id: scene.target},
            highlight_duration=float(settings.selection_ack_s),
        ).to_dict(data)
        outbound_timeouts += int(not bool(outbound.get_state("completed", False)))

    delay_stimulus = "disorientation" if spec.condition_id == "landmark" else "environment_hidden"
    delay = StimUnit("cue_delay", win, kb, runtime=trigger_runtime).add_stim(stim_bank.get(delay_stimulus))
    _set_context(
        delay,
        trial_id=trial_id,
        block_id=block_name,
        condition_id=spec.condition_id,
        phase="cue_delay",
        deadline_s=float(settings.waiting_time_s),
        valid_keys=[],
        factors=factors,
        stim_id=delay_stimulus,
    )
    delay.show(
        duration=float(settings.waiting_time_s),
        onset_trigger=triggers.get("cue_delay_onset"),
    ).to_dict(data)

    response_targets = build_response_targets(stim_bank, settings)
    homing_visuals = build_homing_visuals(stim_bank, spec, settings)
    homing = StimUnit("homing_response", win, kb, runtime=trigger_runtime).add_stim(
        stim_bank.get("homing_prompt"),
        *homing_visuals,
    )
    _set_context(
        homing,
        trial_id=trial_id,
        block_id=block_name,
        condition_id=spec.condition_id,
        phase="homing_response",
        deadline_s=float(settings.homing_deadline_s),
        valid_keys=list(response_targets),
        factors=factors,
        stim_id=f"homing_{spec.condition_id}",
    )
    homing.capture_pointer_sequence(
        targets=response_targets,
        max_selections=1,
        duration=float(settings.homing_deadline_s),
        onset_trigger=triggers.get(f"homing_{spec.condition_id}"),
        selection_trigger=triggers.get("homing_selected"),
        complete_trigger=triggers.get("homing_complete"),
        timeout_trigger=triggers.get("homing_timeout"),
        highlight_duration=0.0,
    ).to_dict(data)

    selections = list(homing.get_state("responses", []) or [])
    selected_cell = selections[0] if selections else None
    metrics = endpoint_metrics(spec, selected_cell, settings)
    data.update(
        **metrics,
        homing_rt_s=homing.get_state("rt", None),
        outbound_timeouts=outbound_timeouts,
        valid_endpoint=selected_cell is not None and not outbound_timeouts,
        timed_out=selected_cell is None,
        outcome="endpoint" if selected_cell else "timeout",
    )

    if selected_cell:
        selected_world = metrics["selected_world"]
        acknowledgement = StimUnit("response_ack", win, kb, runtime=trigger_runtime).add_stim(
            *build_homing_visuals(stim_bank, spec, settings),
            stim_bank.rebuild(
                "selected_marker",
                update_cache=False,
                pos=world_to_screen(selected_world, settings),
            ),
        )
        _set_context(
            acknowledgement,
            trial_id=trial_id,
            block_id=block_name,
            condition_id=spec.condition_id,
            phase="response_ack",
            deadline_s=float(settings.selection_ack_s),
            valid_keys=[],
            factors={**factors, "selected_cell": selected_cell},
            stim_id="selected_endpoint",
        )
        acknowledgement.show(duration=float(settings.selection_ack_s)).to_dict(data)

    interval = StimUnit("inter_trial_interval", win, kb, runtime=trigger_runtime).add_stim(stim_bank.get("fixation"))
    _set_context(
        interval,
        trial_id=trial_id,
        block_id=block_name,
        condition_id=spec.condition_id,
        phase="inter_trial_interval",
        deadline_s=float(settings.inter_trial_interval_s),
        valid_keys=[],
        factors=factors,
        stim_id="fixation",
    )
    interval.show(duration=float(settings.inter_trial_interval_s)).to_dict(data)
    return data
