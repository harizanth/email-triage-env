from typing import Optional, Tuple, Dict, Any
from models import Observation, Action, Reward
from tasks import TASKS
from graders import grade


class EmailTriageEnv:
    """
    OpenEnv environment for Email Triage.
    An AI agent reads an email and must correctly label it,
    assign a priority, and decide if a reply is needed.
    """

    def __init__(self):
        self._current_task_name: Optional[str] = None
        self._current_task: Optional[dict] = None
        self._done: bool = False
        self._steps: int = 0

    def reset(self, task: str = "easy") -> Observation:
        """Reset the environment to a new task."""
        if task not in TASKS:
            raise ValueError(f"Task must be one of: {list(TASKS.keys())}")

        self._current_task_name = task
        self._current_task = TASKS[task]
        self._done = False
        self._steps = 0

        return Observation(
            email_id=self._current_task["email_id"],
            subject=self._current_task["subject"],
            body=self._current_task["body"],
            sender=self._current_task["sender"],
            task_description=self._current_task["task_description"],
        )

    def step(self, action: Action) -> Tuple[Observation, Reward, bool, Dict[str, Any]]:
        """Take a step: agent submits its triage decision."""
        if self._current_task is None:
            raise RuntimeError("Call reset() before step().")
        if self._done:
            raise RuntimeError("Episode is done. Call reset() to start again.")

        self._steps += 1
        self._done = True  # One action per email — episode ends

        reward = grade(action, self._current_task["expected"])

        obs = Observation(
            email_id=self._current_task["email_id"],
            subject=self._current_task["subject"],
            body=self._current_task["body"],
            sender=self._current_task["sender"],
            task_description=self._current_task["task_description"],
        )

        info = {
            "task": self._current_task_name,
            "steps": self._steps,
            "feedback": reward.feedback,
        }

        return obs, reward, self._done, info

    def state(self) -> Dict[str, Any]:
        """Return the current environment state."""
        return {
            "task": self._current_task_name,
            "done": self._done,
            "steps": self._steps,
            "current_email_id": (
                self._current_task["email_id"] if self._current_task else None
            ),
        }
