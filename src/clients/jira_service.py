import os
from atlassian import Jira
from typing import Optional, Dict, Any

class JiraService:
    """
    A wrapper around the atlassian-python-api Jira client.
    """

    def __init__(self, url: Optional[str] = None, username: Optional[str] = None, api_token: Optional[str] = None):
        self.url = url or os.environ.get("JIRA_URL")
        self.username = username or os.environ.get("JIRA_USER_EMAIL") or os.environ.get("JIRA_USERNAME")
        self.api_token = api_token or os.environ.get("JIRA_API_TOKEN")

        if not all([self.url, self.username, self.api_token]):
            raise ValueError("JIRA URL, Username, and API Token are required.")

        self.jira = Jira(
            url=self.url,
            username=self.username,
            password=self.api_token,
            cloud=True
        )

    def create_project(self, key: str, name: str) -> bool:
        """Creates a new JIRA project."""
        try:
            # Note: create_project arguments might vary based on the specific API version/permissions,
            # but this follows the general pattern of the library.
            # Using a simplified template type 'software' providing a leadAccountId might be required in real usage
            # but sticking to basic call as requested.
            self.jira.create_project(key=key, name=name, template_key="com.pyxis.greenhopper.jira:gh-simplified-scrum-classic") 
            return True
        except Exception as e:
            print(f"Error creating project: {e}")
            return False

    def create_issue(self, summary: str, description: str, issue_type: str = "Task", project_key: str = None) -> Optional[str]:
        """Creates a new issue and returns its key."""
        try:
            fields = {
                "project": {"key": project_key},
                "summary": summary,
                "description": description,
                "issuetype": {"name": issue_type},
            }
            result = self.jira.create_issue(fields=fields)
            return result.get("key")
        except Exception as e:
            print(f"Error creating issue: {e}")
            return None

    def update_issue(self, issue_key: str, summary: Optional[str] = None, description: Optional[str] = None) -> bool:
        """Updates an issue's summary or description."""
        fields = {}
        if summary:
            fields["summary"] = summary
        if description:
            fields["description"] = description
        
        if not fields:
            return False

        try:
            self.jira.update_issue(issue_key, fields)
            return True
        except Exception as e:
            print(f"Error updating issue: {e}")
            return False

    def transition_issue(self, issue_key: str, status_name: str) -> bool:
        """Transitions an issue to a new status."""
        try:
            self.jira.set_issue_status(issue_key, status_name)
            return True
        except Exception as e:
            print(f"Error transitioning issue: {e}")
            return False

    def add_comment(self, issue_key: str, comment_text: str) -> bool:
        """Adds a comment to an issue."""
        try:
            self.jira.issue_add_comment(issue_key, comment_text)
            return True
        except Exception as e:
            print(f"Error adding comment: {e}")
            return False

    def get_issue(self, issue_key: str) -> Dict[str, Any]:
        """Gets issue details."""
        try:
            return self.jira.issue(issue_key)
        except Exception as e:
            print(f"Error fetching issue: {e}")
            return {}

    def search_tasks(self, jql: str) -> Dict[str, Any]:
        """Searches for issues using JQL."""
        try:
            return self.jira.jql(jql)
        except Exception as e:
            print(f"Error searching issues: {e}")
            return {}
