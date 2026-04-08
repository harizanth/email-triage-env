from pydantic import BaseModel
from typing import Optional


class Observation(BaseModel):
    email_id: str
    subject: str
    body: str
    sender: str
    task_description: str


class Action(BaseModel):
    label: str          # e.g. "urgent", "spam", "follow-up", "archive"
    priority: int       # 1 (low) to 5 (high)
    reply_needed: bool
    reason: Optional[str] = None


class Reward(BaseModel):
    score: float        # 0.0 to 1.0
    feedback: str
