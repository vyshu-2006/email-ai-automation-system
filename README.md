# 📬 AI-Powered Email Classification & Automation Workflow

> **Automated email orchestration using n8n + Gmail API (OAuth2) + Claude LLM Classifier**

---

## 🧠 What This Does

This project is a fully automated email pipeline that reads incoming Gmail messages, classifies them using a **Large Language Model (Claude)**, and executes the right action — all without any manual input.

Emails are classified into:

| Label | Meaning |
|---|---|
| `hired` | Offer letter or acceptance |
| `not_hired` | Rejection email |
| `interview` | Interview invite or scheduling request |
| `spam` | Promotional / irrelevant email |
| `needs_review` | Ambiguous — routed for manual review |

---

## 🚀 Features

### ⭐ LLM-Powered Email Classification
Replaces brittle keyword rules with a Claude-based classifier that understands context, intent, and tone. For each email, it extracts:
- Subject & sender
- Email body content
- Hiring intent and outcome
- Confidence score (0.0 – 1.0)
- One-sentence classification reason

### ⭐ Seamless Gmail Integration
Via OAuth2 + Gmail API, the workflow can:
- Add custom labels (`Hired`, `Not Hired`, `Interview`, `Spam`)
- Modify threads
- Send contextual auto-reply emails

### ⭐ Google Sheets Logging
Every processed email is automatically appended to a `Log` sheet with timestamp, label, confidence, and LLM reason — ready for analytics.

### ⭐ Smart Workflow Routing
n8n's Switch + IF nodes route each email to the correct automation branch based on label and confidence threshold (`≥ 0.9` for auto-action).

---

## 🧩 Architecture

```
Gmail Trigger
    → Preprocess (clean body, trim)
    → LLM Classifier (Claude via Anthropic API)
    → Parse LLM Response (extract label + confidence)
    → Auto Action Gate (confidence ≥ 0.9?)
    → Switch Label
         ↘ hired        → Add "Hired" Gmail label    → Sheets Log
         ↘ not_hired    → Add "Not Hired" Gmail label → Sheets Log
         ↘ interview    → Auto Reply + Label          → Sheets Log
         ↘ spam         → Add "Spam" Gmail label      → Sheets Log
         ↘ needs_review → Manual Review Branch        → Sheets Log
```

---

## 🧰 Tech Stack

| Tool | Purpose |
|---|---|
| **n8n** | Workflow orchestration |
| **Gmail API (OAuth2)** | Email access, labeling, sending replies |
| **Google Sheets API** | Logging & analytics |
| **Claude (Anthropic API)** | LLM email classification |
| **JavaScript** | Preprocessing & response parsing |

---

## 📂 Repository Contents

```
├── workflow.json      # Importable n8n workflow (LLM version)
└── README.md          # This file
```

---

## 🛠️ Setup Instructions

### 1. Import Workflow into n8n
```
n8n → Workflows → Import from File → select workflow.json
```

### 2. Set Up Anthropic API Credential
1. Go to **n8n → Credentials → New → Header Auth**
2. Header Name: `x-api-key`
3. Header Value: your Anthropic API key (`sk-ant-...`)
4. In the `LLM Classifier` node, link this credential

### 3. Set Up Gmail OAuth2 Credentials
1. Enable **Gmail API** in [Google Cloud Console](https://console.cloud.google.com)
2. Create an OAuth 2.0 Client ID (Web application)
3. Add your n8n redirect URL (e.g. `https://your-n8n.com/rest/oauth2-credential/callback`)
4. Add to n8n Credentials as `Gmail OAuth2`

### 4. Configure Google Sheets
1. Create a Google Sheet with a tab named `Log`
2. Add column headers in row 1:

   `Timestamp | Subject | Label | Confidence | LLM Reason | Message ID`

3. Share the sheet with your Google service account (if using service credentials)
4. Paste the Sheet ID into the `Google Sheets Append Log` node

---

## 🎯 Future Enhancements

- [ ] Sentiment analysis layer on top of classification
- [ ] Auto-generate candidate summaries for HR review
- [ ] Slack / Telegram notifications on high-priority emails
- [ ] Deploy on n8n Cloud or a self-hosted VM
- [ ] Dashboard UI for classification analytics

---

## 💡 Why This Project Matters

This is a real-world automation pattern applicable across **HR & recruitment, sales outreach sorting, and customer support triage**.

It demonstrates practical skills in:
- **AI/LLM integration** (Anthropic API, structured prompting, JSON extraction)
- **Workflow automation** (n8n, conditional routing, polling triggers)
- **API integration** (Gmail OAuth2, Google Sheets, REST)
- **Production-grade engineering** (error handling, confidence thresholds, fallback branches)

---

## 👩‍💻 Author

**Moturi Vaishnavi**

Built as a portfolio project showcasing AI engineering + automation + API integration skills.
