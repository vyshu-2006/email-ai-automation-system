"""
AI Email Automation System
--------------------------
This project uses n8n for workflow orchestration with:
- LLM-based email classification (OpenAI/Gemini)
- Gmail OAuth2 API integration  
- Google Sheets logging
- Auto-reply with Switch-node routing

Workflow processes 100+ emails per run with 70% reduction in manual handling.
"""

def get_workflow_info():
    return {
        "tool": "n8n",
        "classifier": "LLM (OpenAI/Gemini)",
        "integrations": ["Gmail API", "Google Sheets", "OAuth2"],
        "throughput": "100+ emails/run",
        "time_saved": "70%"
    }

if __name__ == "__main__":
    info = get_workflow_info()
    for key, value in info.items():
        print(f"{key}: {value}")
