# 📧 EmailTriageEnv — OpenEnv Environment

An OpenEnv-compatible reinforcement learning environment where an AI agent
triages emails by assigning labels, priorities, and deciding if a reply is needed.

---

## 🌍 Real-World Motivation

Email triage is a task performed by millions of support agents, operations teams,
and managers every day. Automating this accurately saves hours of manual work and
prevents critical emails from being missed. This environment trains agents to make
these decisions reliably across easy, medium, and ambiguous (hard) cases.

---

## 📦 Observation Space

| Field | Type | Description |
|-------|------|-------------|
| `email_id` | string | Unique identifier for the email |
| `subject` | string | Email subject line |
| `body` | string | Email body content |
| `sender` | string | Sender email address |
| `task_description` | string | Instructions for the agent |

---

## 🎮 Action Space

| Field | Type | Description |
|-------|------|-------------|
| `label` | string | One of: `urgent`, `spam`, `follow-up`, `archive` |
| `priority` | int | 1 (low priority) to 5 (high priority) |
| `reply_needed` | bool | Whether a reply should be sent |
| `reason` | string (optional) | Agent's reasoning |

---

## 🎯 Tasks

| Task | Difficulty | Description |
|------|------------|-------------|
| `easy` | Easy | Production server outage — clearly urgent |
| `medium` | Medium | Manager requesting budget revision by end of week |
| `hard` | Hard | Phishing email disguised as a prize notification |

---

## 🏆 Reward Function

Rewards are scored from **0.0 to 1.0** with partial credit:

- **Label correct** → +0.4
- **Priority exact** → +0.3 (partial +0.15 if within 1)
- **Reply decision correct** → +0.3

---

## 🚀 Setup & Usage

### Install dependencies
```bash
pip install -r requirements.txt
```

### Run the baseline
```bash
export OPENAI_API_KEY=your_key_here
python inference.py
```

### Docker
```bash
docker build -t email-triage-env .
docker run -e OPENAI_API_KEY=your_key email-triage-env
```

---

## 📊 Baseline Scores

| Task | Score |
|------|-------|
| easy | 1.0 |
| medium | 1.0 |
| hard | 1.0 |
| **Average** | **1.0** |

---

## 🔧 Environment Variables

| Variable | Default | Required |
|----------|---------|----------|
| `OPENAI_API_KEY` | — | ✅ Yes |
| `API_BASE_URL` | `https://api.openai.com/v1` | No |
| `MODEL_NAME` | `gpt-4o-mini` | No |
| `HF_TOKEN` | — | Only for HF deployment |
