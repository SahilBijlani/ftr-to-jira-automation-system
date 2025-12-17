import os
from dotenv import load_dotenv

load_dotenv()

CONFLUENCE = {
    "base_url": os.getenv("CONFLUENCE_BASE_URL"),
    "email": os.getenv("CONFLUENCE_EMAIL"),
    "token": os.getenv("CONFLUENCE_API_TOKEN"),
    "page_id": os.getenv("CONFLUENCE_PAGE_ID"),
}

JIRA = {
    "base_url": os.getenv("JIRA_BASE_URL"),
    "email": os.getenv("JIRA_EMAIL"),
    "token": os.getenv("JIRA_API_TOKEN"),
    "project_key": os.getenv("DEFAULT_PROJECT_KEY"),
    "story_points_field": os.getenv("STORY_POINTS_FIELD"),
}



OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.1:8b")
