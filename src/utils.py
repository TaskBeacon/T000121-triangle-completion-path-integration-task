from __future__ import annotations

import math
import re
from dataclasses import dataclass
from statistics import mean
from typing import Any, Iterable, Mapping, Sequence


CONDITIONS = ("self_motion", "landmark", "combined", "conflict")


class PortableRng:
    """Small deterministic RNG mirrored by the web port."""

    def __init__(self, seed: int) -> None:
        self.state = int(seed) & 0xFFFFFFFF

    def random(self) -> float:
        self.state = (1664525 * self.state + 1013904223) & 0xFFFFFFFF
        return self.state / 4294967296.0

    def uniform(self, low: float, high: float) -> float:
        return float(low) + (float(high) - float(low)) * self.random()

    def shuffle(self, values: list[Any]) -> None:
        for index in range(len(values) - 1, 0, -1):
            other = int(self.random() * (index + 1))
            values[index], values[other] = values[other], values[index]


@dataclass(frozen=True)
class NavigationTrial:
    condition_id: str
    layout_id: str
    trial_index_in_condition: int
    conflict_rotation_deg: float
    start_world: tuple[float, float]
    home_world: tuple[float, float]
    second_world: tuple[float, float]
    final_world: tuple[float, float]
    landmark_world: tuple[tuple[float, float], ...]

    def to_dict(self) -> dict[str, Any]:
        return {
            "condition_id": self.condition_id,
            "layout_id": self.layout_id,
            "trial_index_in_condition": self.trial_index_in_condition,
            "conflict_rotation_deg": self.conflict_rotation_deg,
            "start_world": list(self.start_world),
            "home_world": list(self.home_world),
            "second_world": list(self.second_world),
            "final_world": list(self.final_world),
            "landmark_world": [list(point) for point in self.landmark_world],
        }


@dataclass
class OutboundScene:
    visuals: list[Any]
    target: Any
    target_id: str


def _point(value: Sequence[float]) -> tuple[float, float]:
    return float(value[0]), float(value[1])


def portable_hash(text: str) -> int:
    value = 2166136261
    for byte in str(text).encode("utf-8"):
        value ^= byte
        value = (value * 16777619) & 0xFFFFFFFF
    return value


def validate_protocol(raw, mode):
    task = raw["task"]
    if mode == "human":
        if any(key in raw for key in ("sim", "qa", "responder")) or task["total_trials"] != 40:
            raise ValueError("Expected forty research trials")
        timing = raw["timing"]
        if (timing["outbound_goal_deadline_s"], timing["waiting_time_s"], timing["homing_deadline_s"]) != (15, 20, 30):
            raise ValueError("Invalid research timing")
    elif mode not in raw:
        raise ValueError("Missing synthetic profile")
    if (task["total_blocks"] != 1 or task["total_trials"] != task["trial_per_block"]
            or task["trials_per_block"] != task["total_trials"] or task["seed_mode"] != "same_across_sub"
            or tuple(task["conditions"]) != CONDITIONS or task["conflict_rotation_deg"] != 15
            or (task["response_grid_columns"], task["response_grid_rows"]) != (14, 18)
            or len({x["id"] for x in task["outbound_layouts"]}) != 4 or len(task["outbound_layouts"]) != 4):
        raise ValueError("Unexpected navigation design")


def schedule_seed(settings, participant_id):
    return portable_hash(f"{int(settings.overall_seed)}|{participant_id}|triangle-completion")


def generate_trial_specs(settings: Any, participant_id: Any = "anonymous") -> list[NavigationTrial]:
    total_trials = int(settings.total_trials)
    if total_trials <= 0 or total_trials % len(CONDITIONS) != 0:
        raise ValueError("total_trials must be a positive multiple of four")
    layouts = list(settings.outbound_layouts)
    if len(layouts) < 4:
        raise ValueError("at least four outbound layouts are required")
    landmarks = tuple(_point(item) for item in settings.landmark_positions_m)
    if len(landmarks) != 3:
        raise ValueError("the rich virtual environment requires three landmarks")
    start = _point(settings.start_position_m)
    jitter = float(settings.target_jitter_m)
    rotation = float(settings.conflict_rotation_deg)
    rng = PortableRng(schedule_seed(settings, participant_id))
    per_condition = total_trials // len(CONDITIONS)
    specs: list[NavigationTrial] = []
    for offset, condition in enumerate(CONDITIONS):
        for index in range(per_condition):
            layout = dict(layouts[(index + offset) % len(layouts)])
            home_base = _point(layout["home"])
            second_base = _point(layout["second"])
            final_base = _point(layout["final"])
            home = (home_base[0] + rng.uniform(-jitter, jitter), home_base[1] + rng.uniform(-jitter, jitter))
            second = (second_base[0] + rng.uniform(-jitter, jitter), second_base[1] + rng.uniform(-jitter, jitter))
            conflict = rotation * (1.0 if (index + index // 4) % 2 == 0 else -1.0) if condition == "conflict" else 0.0
            specs.append(
                NavigationTrial(
                    condition_id=condition,
                    layout_id=str(layout["id"]),
                    trial_index_in_condition=index,
                    conflict_rotation_deg=conflict,
                    start_world=start,
                    home_world=home,
                    second_world=second,
                    final_world=final_base,
                    landmark_world=landmarks,
                )
            )
    rng.shuffle(specs)
    return specs


def rotate_point(point: Sequence[float], origin: Sequence[float], angle_deg: float) -> tuple[float, float]:
    theta = math.radians(float(angle_deg))
    px, py = float(point[0]) - float(origin[0]), float(point[1]) - float(origin[1])
    return (
        float(origin[0]) + px * math.cos(theta) - py * math.sin(theta),
        float(origin[1]) + px * math.sin(theta) + py * math.cos(theta),
    )


def world_to_screen(point: Sequence[float], settings: Any) -> list[float]:
    scale = float(settings.world_scale_px_per_m)
    offset = list(settings.arena_offset_px)
    return [float(point[0]) * scale + float(offset[0]), float(point[1]) * scale + float(offset[1])]


def homing_landmarks(spec: NavigationTrial) -> tuple[tuple[float, float], ...]:
    if spec.condition_id == "self_motion":
        return ()
    if spec.condition_id == "conflict":
        return tuple(rotate_point(point, spec.final_world, spec.conflict_rotation_deg) for point in spec.landmark_world)
    return spec.landmark_world


def landmark_defined_home(spec: NavigationTrial) -> tuple[float, float]:
    if spec.condition_id == "conflict":
        return rotate_point(spec.home_world, spec.final_world, spec.conflict_rotation_deg)
    return spec.home_world


def _arena_base(stim_bank: Any, settings: Any, *, hidden: bool) -> list[Any]:
    width = float(settings.environment_size_m[0]) * float(settings.world_scale_px_per_m)
    height = float(settings.environment_size_m[1]) * float(settings.world_scale_px_per_m)
    return [
        stim_bank.rebuild(
            "hidden_field" if hidden else "field_boundary",
            update_cache=False,
            width=width,
            height=height,
            pos=list(settings.arena_offset_px),
        )
    ]


def _landmark_visuals(stim_bank: Any, points: Iterable[Sequence[float]], settings: Any) -> list[Any]:
    visuals: list[Any] = []
    for point in points:
        pos = world_to_screen(point, settings)
        visuals.append(stim_bank.rebuild("landmark_outer", update_cache=False, pos=pos))
        visuals.append(stim_bank.rebuild("landmark_inner", update_cache=False, pos=pos))
    return visuals


def build_outbound_scene(stim_bank: Any, spec: NavigationTrial, stage_index: int, settings: Any) -> OutboundScene:
    if stage_index not in (0, 1, 2):
        raise ValueError("stage_index must be 0, 1, or 2")
    current_points = (spec.start_world, spec.home_world, spec.second_world)
    target_points = (spec.home_world, spec.second_world, spec.final_world)
    target_id = f"goal_{stage_index + 1}"
    visuals = _arena_base(stim_bank, settings, hidden=False)
    visuals.extend(_landmark_visuals(stim_bank, spec.landmark_world, settings))
    visuals.append(stim_bank.rebuild("current_marker", update_cache=False, pos=world_to_screen(current_points[stage_index], settings)))
    target = stim_bank.rebuild("goal_marker", update_cache=False, pos=world_to_screen(target_points[stage_index], settings))
    visuals.append(target)
    return OutboundScene(visuals=visuals, target=target, target_id=target_id)


def build_homing_visuals(stim_bank: Any, spec: NavigationTrial, settings: Any) -> list[Any]:
    hidden = spec.condition_id == "self_motion"
    visuals = _arena_base(stim_bank, settings, hidden=hidden)
    visuals.extend(_landmark_visuals(stim_bank, homing_landmarks(spec), settings))
    visuals.append(stim_bank.rebuild("current_marker", update_cache=False, pos=world_to_screen(spec.final_world, settings)))
    return visuals


def grid_cell_id(column: int, row: int) -> str:
    return f"cell_c{int(column):02d}_r{int(row):02d}"


def cell_world(column: int, row: int, settings: Any) -> tuple[float, float]:
    width, height = float(settings.environment_size_m[0]), float(settings.environment_size_m[1])
    columns, rows = int(settings.response_grid_columns), int(settings.response_grid_rows)
    return (
        -width / 2.0 + (int(column) + 0.5) * width / columns,
        -height / 2.0 + (int(row) + 0.5) * height / rows,
    )


def nearest_cell_id(point: Sequence[float], settings: Any) -> str:
    width, height = float(settings.environment_size_m[0]), float(settings.environment_size_m[1])
    columns, rows = int(settings.response_grid_columns), int(settings.response_grid_rows)
    column = min(columns - 1, max(0, int((float(point[0]) + width / 2.0) / width * columns)))
    row = min(rows - 1, max(0, int((float(point[1]) + height / 2.0) / height * rows)))
    return grid_cell_id(column, row)


def decode_cell_id(cell_id: str, settings: Any) -> tuple[float, float]:
    match = re.fullmatch(r"cell_c([0-9]{2})_r([0-9]{2})", cell_id)
    if not match:
        raise ValueError("Malformed endpoint ID")
    col, row = map(int, match.groups())
    if col >= settings.response_grid_columns or row >= settings.response_grid_rows:
        raise ValueError("Endpoint outside grid")
    return cell_world(col, row, settings)


def build_response_targets(stim_bank: Any, settings: Any) -> dict[str, Any]:
    columns, rows = int(settings.response_grid_columns), int(settings.response_grid_rows)
    scale = float(settings.world_scale_px_per_m)
    cell_width = float(settings.environment_size_m[0]) * scale / columns
    cell_height = float(settings.environment_size_m[1]) * scale / rows
    targets: dict[str, Any] = {}
    for column in range(columns):
        for row in range(rows):
            cell_id = grid_cell_id(column, row)
            targets[cell_id] = stim_bank.rebuild(
                "response_cell",
                update_cache=False,
                width=cell_width,
                height=cell_height,
                pos=world_to_screen(cell_world(column, row, settings), settings),
            )
    return targets


def angular_difference_deg(value: float, reference: float) -> float:
    return (float(value) - float(reference) + 180.0) % 360.0 - 180.0


def endpoint_metrics(spec: NavigationTrial, selected_cell: str | None, settings: Any) -> dict[str, Any]:
    if not selected_cell:
        return {
            "selected_cell": None,
            "selected_world": None,
            "endpoint_error_m": None,
            "heading_error_deg": None,
            "distance_to_landmark_home_m": None,
            "relative_landmark_proximity": None,
        }
    selected = decode_cell_id(selected_cell, settings)
    final = spec.final_world
    true_home = spec.home_world
    landmark_home = landmark_defined_home(spec)
    endpoint_error = math.dist(selected, true_home)
    selected_heading = math.degrees(math.atan2(selected[1] - final[1], selected[0] - final[0]))
    true_heading = math.degrees(math.atan2(true_home[1] - final[1], true_home[0] - final[0]))
    landmark_distance = math.dist(selected, landmark_home)
    denominator = endpoint_error + landmark_distance
    proximity = endpoint_error / denominator if spec.condition_id == "conflict" and denominator > 0 else None
    return {
        "selected_cell": selected_cell,
        "selected_world": list(selected),
        "endpoint_error_m": endpoint_error,
        "heading_error_deg": angular_difference_deg(selected_heading, true_heading),
        "distance_to_landmark_home_m": landmark_distance,
        "relative_landmark_proximity": proximity,
    }


def summarize_trials(rows: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    records = [dict(row) for row in rows]
    def finite(v):
        return type(v) in (int, float) and math.isfinite(v)

    valid = [row for row in records if not row.get("timed_out") and not row.get("outbound_timeouts")
             and finite(row.get("endpoint_error_m")) and row["endpoint_error_m"] >= 0]
    errors = [float(row["endpoint_error_m"]) for row in valid]
    heading = [abs(float(row["heading_error_deg"])) for row in valid if finite(row.get("heading_error_deg"))]
    return {
        "trial_count": len(records),
        "valid_endpoints": len(valid),
        "timeouts": sum(bool(row.get("timed_out")) for row in records),
        "mean_endpoint_error_m": mean(errors) if errors else None,
        "mean_absolute_heading_error_deg": mean(heading) if heading else None,
    }
