from __future__ import annotations

from contextlib import nullcontext
from functools import partial
from pathlib import Path
from typing import Any

import pandas as pd
from psychopy import core
from psyflow import (
    BlockUnit,
    StimBank,
    StimUnit,
    SubInfo,
    TaskRunOptions,
    TaskSettings,
    context_from_config,
    initialize_exp,
    initialize_triggers,
    load_config,
    parse_task_run_options,
    reset_trial_counter,
    runtime_context,
    set_trial_context,
)

from src.utils import validate_protocol, schedule_seed
from src import generate_trial_specs, run_trial, summarize_trials


MODES = ("human", "qa", "sim")
DEFAULT_CONFIG_BY_MODE = {
    "human": "config/config.yaml",
    "qa": "config/config_qa.yaml",
    "sim": "config/config_scripted_sim.yaml",
}


def _format_metric(value: Any, suffix: str = "") -> str:
    return "--" if value is None else f"{float(value):.2f}{suffix}"


def _continue_screen(bank, stim_id, win, kb, triggers, *, formats=None, onset=None) -> None:
    stimulus = bank.get_and_format(stim_id, **(formats or {})) if formats else bank.get(stim_id)
    unit = StimUnit(stim_id, win, kb, runtime=triggers).add_stim(stimulus)
    set_trial_context(
        unit,
        trial_id=stim_id,
        phase=stim_id,
        deadline_s=None,
        valid_keys=["space"],
        block_id=stim_id,
        condition_id="triangle_completion",
        task_factors={"stage": stim_id},
        stim_id=stim_id,
    )
    if onset is not None:
        triggers.send(onset)
    unit.wait_and_continue(keys=["space"])


def run(options: TaskRunOptions) -> None:
    task_root = Path(__file__).resolve().parent
    config = load_config(str(options.config_path))
    validate_protocol(config["raw"], options.mode)
    output_dir, scope, context = None, nullcontext(), None
    if options.mode in ("qa", "sim"):
        context = context_from_config(task_dir=task_root, config=config, mode=options.mode)
        validate_protocol(config["raw"], options.mode)
    output_dir, scope = context.output_dir, runtime_context(context)

    with scope:
        if options.mode == "qa":
            subject = {"subject_id": "qa121"}
        elif options.mode == "sim":
            subject = {"subject_id": str(context.session.participant_id or "sim121")}
        else:
            subject = SubInfo(config["subform_config"]).collect()

        settings = TaskSettings.from_dict(config["task_config"])
        settings.add_subinfo(subject)
        settings.run_mode = options.mode
        settings.schedule_seed = schedule_seed(settings, subject["subject_id"])
        settings.block_seed = [settings.schedule_seed]
        if output_dir is not None:
            output_dir.mkdir(parents=True, exist_ok=True)
            settings.save_path = str(output_dir)
            prefix = "qa" if options.mode == "qa" else "sim"
            settings.res_file = str(output_dir / f"{prefix}_trace.csv")
            settings.log_file = str(output_dir / f"{prefix}_psychopy.log")
            settings.json_file = str(output_dir / f"{prefix}_settings.json")

        settings.triggers = config["trigger_config"]
        triggers = initialize_triggers(mock=True) if options.mode in ("qa", "sim") else initialize_triggers(config)
        win, kb = initialize_exp(settings)
        bank = StimBank(win, config["stim_config"]).preload_all()
        settings.save_to_json()
        reset_trial_counter()

        triggers.send(settings.triggers.get("experiment_start"))
        _continue_screen(bank, "instruction", win, kb, triggers, onset=settings.triggers.get("instruction"))
        _continue_screen(bank, "task_reminder", win, kb, triggers)

        plans = generate_trial_specs(settings, subject.get("subject_id", "anonymous"))
        rows: list[dict[str, Any]] = []
        (
            BlockUnit(
                block_id="test",
                block_idx=0,
                settings=settings,
                window=win,
                keyboard=kb,
                n_trials=len(plans),
                seed=settings.schedule_seed,
            )
            .add_condition(plans)
            .on_start(lambda _: triggers.send(settings.triggers.get("block_start")))
            .on_end(lambda _: triggers.send(settings.triggers.get("block_end")))
            .run_trial(
                partial(
                    run_trial,
                    stim_bank=bank,
                    trigger_runtime=triggers,
                    block_id="test",
                    block_idx=0,
                )
            )
            .to_dict(rows)
        )

        result_path = Path(settings.res_file)
        result_path.parent.mkdir(parents=True, exist_ok=True)
        pd.DataFrame(rows).to_csv(result_path, index=False)
        summary = summarize_trials(rows)
        _continue_screen(
            bank,
            "good_bye",
            win,
            kb,
            triggers,
            formats={
                "valid_endpoints": summary["valid_endpoints"],
                "trial_count": summary["trial_count"],
                "mean_error": _format_metric(summary["mean_endpoint_error_m"], " 米"),
                "mean_heading": _format_metric(summary["mean_absolute_heading_error_deg"], "°"),
            },
        )
        triggers.send(settings.triggers.get("experiment_end"))
        triggers.close()
        win.close()
        core.quit()


def main() -> None:
    run(
        parse_task_run_options(
            task_root=Path(__file__).resolve().parent,
            description="Run the Triangle Completion / Path Integration Task.",
            default_config_by_mode=DEFAULT_CONFIG_BY_MODE,
            modes=MODES,
        )
    )


if __name__ == "__main__":
    main()
