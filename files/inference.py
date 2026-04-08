"""
Baseline inference script for EmailTriageEnv.
Runs a language model against all 3 tasks and reports scores.

Environment variables:
    API_BASE_URL   - OpenAI-compatible API base URL (default: https://api.openai.com/v1)
    MODEL_NAME     - Model to use (default: gpt-4o-mini)
    HF_TOKEN       - Hugging Face token (no default — must be set by user)
    OPENAI_API_KEY - Your OpenAI API key
"""

import os
import json
import openai
from environment import EmailTriageEnv
from models import Action

# --- Config from environment variables ---
API_BASE_URL = "https://openrouter.ai/api/v1"
MODEL_NAME = "openai/gpt-4o-mini"
OPENAI_API_KEY = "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"

client = openai.OpenAI(
    api_key=OPENAI_API_KEY,
    base_url=API_BASE_URL,
)

SYSTEM_PROMPT = """You are an expert email triage assistant.
Given an email, you must respond with ONLY a valid JSON object with these fields:
- label: one of "urgent", "spam", "follow-up", "archive"
- priority: integer from 1 (low) to 5 (high)
- reply_needed: true or false
- reason: a brief explanation

Example:
{
  "label": "urgent",
  "priority": 5,
  "reply_needed": true,
  "reason": "Production is down and needs immediate attention."
}
Respond ONLY with the JSON. No extra text."""


def run_inference(task_name: str) -> float:
    env = EmailTriageEnv()
    obs = env.reset(task=task_name)

    user_message = f"""Subject: {obs.subject}
From: {obs.sender}
Body: {obs.body}

Task: {obs.task_description}"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message},
        ],
        temperature=0,
    )

    raw = response.choices[0].message.content.strip()

    # Parse JSON response
    try:
        parsed = json.loads(raw)
        action = Action(
            label=parsed.get("label", "archive"),
            priority=int(parsed.get("priority", 1)),
            reply_needed=bool(parsed.get("reply_needed", False)),
            reason=parsed.get("reason", ""),
        )
    except Exception as e:
        print(f"  ⚠️  Failed to parse model response: {e}")
        print(f"  Raw response: {raw}")
        action = Action(label="archive", priority=1, reply_needed=False)

    _, reward, _, info = env.step(action)
    print(f"  Task: {task_name}")
    print(f"  Score: {reward.score}")
    print(f"  Feedback: {reward.feedback}")
    return reward.score


if __name__ == "__main__":
    print("=" * 50)
    print("EmailTriageEnv — Baseline Inference")
    print("=" * 50)

    total = 0.0
    tasks = ["easy", "medium", "hard"]

    for task in tasks:
        print(f"\n🔹 Running task: {task}")
        score = run_inference(task)
        total += score

    avg = round(total / len(tasks), 3)
    print(f"\n{'=' * 50}")
    print(f"✅ Average Score: {avg} / 1.0")
    print("=" * 50)
