from __future__ import annotations

import random as _py_random
from dataclasses import dataclass
from typing import Any

from psyflow.sim.contracts import Action, Feedback, Observation, SessionInfo


@dataclass
class TaskSamplerResponder:
    response_rate: float = 0.95
    endpoint_noise_cells: int = 1
    rt_mean_s: float = 0.12
    rt_sd_s: float = 0.02
    continue_key: str = "space"

    def __post_init__(self) -> None:
        self._rng: Any = None
        self.response_rate = min(1.0, max(0.0, float(self.response_rate)))
        self.endpoint_noise_cells = max(0, int(self.endpoint_noise_cells))

    def start_session(self, session: SessionInfo, rng: Any) -> None:
        self._rng = rng

    def on_feedback(self, fb: Feedback) -> None:
        return None

    def end_session(self) -> None:
        self._rng = None

    def _random(self) -> float:
        return float(self._rng.random()) if self._rng is not None else float(_py_random.random())

    def _choice(self, values: list[str]) -> str:
        if self._rng is not None and hasattr(self._rng, "choice"):
            return str(self._rng.choice(values))
        return str(_py_random.choice(values))

    def _rt(self) -> float:
        if self._rng is not None and hasattr(self._rng, "normal"):
            value = float(self._rng.normal(self.rt_mean_s, self.rt_sd_s))
        elif self._rng is not None and hasattr(self._rng, "gauss"):
            value = float(self._rng.gauss(self.rt_mean_s, self.rt_sd_s))
        else:
            value = float(_py_random.gauss(self.rt_mean_s, self.rt_sd_s))
        return max(0.01, value)

    @staticmethod
    def _nearby_cell(cell_id: str, valid: list[str], radius: int, choose) -> str:
        if radius <= 0 or cell_id not in valid:
            return cell_id if cell_id in valid else valid[0]
        try:
            _, col_text, row_text = cell_id.split("_")
            col, row = int(col_text[1:]), int(row_text[1:])
        except (ValueError, IndexError):
            return cell_id
        candidates: list[str] = []
        for dc in range(-radius, radius + 1):
            for dr in range(-radius, radius + 1):
                candidate = f"cell_c{col + dc:02d}_r{row + dr:02d}"
                if candidate in valid:
                    candidates.append(candidate)
        return choose(candidates or [cell_id])

    def act(self, obs: Observation) -> Action:
        valid = [str(key) for key in (obs.valid_keys or [])]
        if not valid:
            return Action(key=None, rt_s=None, meta={"source": "triangle_completion_sampler"})
        factors = dict(obs.task_factors or {})
        stage = str(factors.get("stage", ""))
        if stage.startswith("outbound_goal_"):
            target_id = str(factors.get("target_id", valid[0]))
            key = target_id if target_id in valid else valid[0]
            return Action(key=key, rt_s=self._rt(), meta={"source": "triangle_completion_sampler"})
        if stage == "homing_response":
            if self._random() > self.response_rate:
                return Action(key=None, rt_s=None, meta={"source": "triangle_completion_sampler", "outcome": "timeout"})
            correct = str(factors.get("correct_cell_id", valid[0]))
            key = self._nearby_cell(correct, valid, self.endpoint_noise_cells, self._choice)
            return Action(key=key, rt_s=self._rt(), meta={"source": "triangle_completion_sampler", "outcome": "endpoint"})
        key = self.continue_key if self.continue_key in valid else valid[0]
        return Action(key=key, rt_s=0.01, meta={"source": "triangle_completion_sampler"})

