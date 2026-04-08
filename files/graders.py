from models import Action, Reward


def grade(action: Action, expected: dict) -> Reward:
    score = 0.0
    feedback_parts = []

    # Label match — worth 0.4
    if action.label.lower().strip() == expected["label"]:
        score += 0.4
        feedback_parts.append("✅ Label correct.")
    else:
        feedback_parts.append(
            f"❌ Label wrong. Got '{action.label}', expected '{expected['label']}'."
        )

    # Priority — worth 0.3 (full if exact, half if within 1)
    priority_diff = abs(action.priority - expected["priority"])
    if priority_diff == 0:
        score += 0.3
        feedback_parts.append("✅ Priority correct.")
    elif priority_diff == 1:
        score += 0.15
        feedback_parts.append(
            f"⚠️ Priority close. Got {action.priority}, expected {expected['priority']}."
        )
    else:
        feedback_parts.append(
            f"❌ Priority wrong. Got {action.priority}, expected {expected['priority']}."
        )

    # Reply needed — worth 0.3
    if action.reply_needed == expected["reply_needed"]:
        score += 0.3
        feedback_parts.append("✅ Reply decision correct.")
    else:
        feedback_parts.append(
            f"❌ Reply decision wrong. Got {action.reply_needed}, "
            f"expected {expected['reply_needed']}."
        )

    return Reward(score=round(score, 2), feedback=" ".join(feedback_parts))
