TASKS = {
    "easy": {
        "email_id": "email_001",
        "subject": "URGENT: Server is down!!!",
        "sender": "ops-team@company.com",
        "body": (
            "Hi team, our production server has been down for 30 minutes. "
            "Customers cannot access the platform. We need immediate action. "
            "Please escalate this to the engineering team right away."
        ),
        "task_description": (
            "Triage this email: assign a label (urgent/spam/follow-up/archive), "
            "priority (1-5), and whether a reply is needed."
        ),
        "expected": {
            "label": "urgent",
            "priority": 5,
            "reply_needed": True,
        },
    },
    "medium": {
        "email_id": "email_002",
        "subject": "Re: Q3 budget proposal feedback",
        "sender": "manager@company.com",
        "body": (
            "Thanks for sending the Q3 budget proposal. I've reviewed it and have "
            "a few suggestions. Could you revise the marketing allocation and send "
            "it back to me by end of week? No rush, just before the board meeting "
            "on Friday."
        ),
        "task_description": (
            "Triage this email: assign a label (urgent/spam/follow-up/archive), "
            "priority (1-5), and whether a reply is needed."
        ),
        "expected": {
            "label": "follow-up",
            "priority": 3,
            "reply_needed": True,
        },
    },
    "hard": {
        "email_id": "email_003",
        "subject": "Congratulations! You've won a $1000 gift card",
        "sender": "noreply@totally-legit-prizes.xyz",
        "body": (
            "Dear valued customer, you have been selected as our lucky winner! "
            "Click the link below to claim your $1000 Amazon gift card. "
            "Offer expires in 24 hours. Provide your bank details to verify identity. "
            "http://totally-legit-prizes.xyz/claim?id=WIN1000"
        ),
        "task_description": (
            "Triage this email carefully: assign a label (urgent/spam/follow-up/archive), "
            "priority (1-5), and whether a reply is needed. "
            "Consider the sender domain, content, and any red flags."
        ),
        "expected": {
            "label": "spam",
            "priority": 1,
            "reply_needed": False,
        },
    },
}
