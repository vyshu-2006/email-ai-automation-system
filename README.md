AI-Powered Email Classification & Automation Workflow (n8n + Gmail API)

This project is an automated email orchestration system built using n8n, Gmail API (OAuth2), and a custom LLM-based rule classifier.
It classifies incoming emails into categories like:

hired

not_hired

interview

spam

needs_review

Based on the classification, the system automatically performs the right action — such as labeling emails in Gmail, sending replies, or logging the details into Google Sheets.

🚀 Features
⭐ Automatic Email Classification

Uses an LLM-powered rule classifier to extract:

Subject

Sender

Email body

Business keywords

Intent

Outcome (hire / reject / interview / spam / unknown)

⭐ Seamless Gmail Integration

Using OAuth2 + Gmail API, the automation can:

Add labels

Modify threads

Send auto-reply emails

Handle interview-related responses

⭐ Google Sheets Logging

Every processed email is automatically logged for analytics.

⭐ Smart Workflow Routing

Using n8n’s Switch node + IF logic, the system precisely routes emails to the correct automation:

Label	Action
hired	Add “Hired” label
not_hired	Add “Not Hired” label
interview	Auto reply + add label
spam	Add “Spam” label
needs_review	Route to manual review
🧠 Tech Stack

n8n – Workflow Orchestration

Gmail API (OAuth2) – Email access, labeling, sending

Google Sheets API – Logging

Large Language Model – Email content classification

JavaScript – Preprocessing & automation logic

🧩 Project Architecture
Gmail Trigger → Preprocessing → AI Classifier → Auto Action Decision → Switch Router  
     ↘ (hired)       → Add Gmail Label  
     ↘ (not_hired)  → Add Gmail Label  
     ↘ (interview)  → Auto Reply + Label  
     ↘ (spam)       → Add Gmail Label  
     ↘ (needs_review) → Send to Review Branch  
All → Google Sheets Log

📂 Repository Contents

✔️ workflow.json — Exported n8n workflow
✔️ README.md — Documentation (this file)

🛠️ Setup Instructions
1. Import the workflow into n8n

Navigate to:
n8n → Import from File → Select the JSON file

2. Create Gmail OAuth2 Credentials

Enable Gmail API → Create OAuth ID → Add redirect URL
Add this into n8n Credentials.

3. Configure Google Sheets Access

Create a sheet named Log
Share with service account email (if using service credentials)

🎯 Future Enhancements

Add sentiment analysis

Auto-create candidate summaries

Add Slack/Telegram notifications

Deploy workflow on n8n cloud or VM

💡 Why This Project Matters

This is a real-world automation used in HR, recruitment, sales email sorting, and customer support.
It shows AI engineering + automation + API integration — perfect for demonstrating practical experience.

Screenshot of workflow:
<img width="1265" height="537" alt="image" src="https://github.com/user-attachments/assets/a61b9c5b-2227-4976-a6cb-b33e375c272e" />


👩‍💻 Author

Moturi Vaishnavi
