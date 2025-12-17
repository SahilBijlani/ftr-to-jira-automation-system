from langchain.tools import tool
import json
import requests
from requests.auth import HTTPBasicAuth
from app.config import CONFLUENCE, JIRA


# ---------------------------
# FETCH LATEST FTR
# ---------------------------
@tool
def fetch_latest_ftr(input: str) -> str:
    """
    Fetch the FTR document from Confluence using PAGE ID.
    Input is ignored.
    """
    page_id = CONFLUENCE["page_id"]

    url = f"{CONFLUENCE['base_url']}/rest/api/content/{page_id}"
    auth = HTTPBasicAuth(CONFLUENCE["email"], CONFLUENCE["token"])

    params = {"expand": "body.storage"}

    res = requests.get(url, auth=auth, params=params)
    res.raise_for_status()

    return res.json()["body"]["storage"]["value"]


# ---------------------------
# CREATE JIRA STORY (STRING INPUT ONLY)
# ---------------------------
@tool
def create_jira_story(input: str) -> str:
    """
    Input MUST be JSON string:
    {
      "title": "...",
      "description": "...",
      "story_points": 3
    }
    """
    data = json.loads(input)

    title = data["title"]
    description = data["description"]
    story_points = data["story_points"]

    url = f"{JIRA['base_url']}/rest/api/3/issue"
    auth = HTTPBasicAuth(JIRA["email"], JIRA["token"])

    payload = {
        "fields": {
            "project": {"key": JIRA["project_key"]},
            "summary": title,
            "issuetype": {"name": "Story"},
            JIRA["story_points_field"]: story_points,
            "description": {
                "type": "doc",
                "version": 1,
                "content": [
                    {
                        "type": "paragraph",
                        "content": [
                            {"type": "text", "text": description}
                        ]
                    }
                ]
            }
        }
    }

    res = requests.post(
        url,
        auth=auth,
        headers={"Content-Type": "application/json"},
        json=payload
    )
    res.raise_for_status()

    return f"Created Jira Story: {res.json()['key']}"
