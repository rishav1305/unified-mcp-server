import asyncio
import os
import argparse
import json
from typing import Optional
from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP

try:
    from src.clients.confluence_client import ConfluenceClient
    from src.clients.jira_service import JiraService
except ImportError:
    from clients.confluence_client import ConfluenceClient
    from clients.jira_service import JiraService

load_dotenv()

# Initialize FastMCP Server
mcp = FastMCP("Atlassian Unified Server")

# Initialize Clients
confluence_client: Optional[ConfluenceClient] = None
jira_service: Optional[JiraService] = None

def get_confluence_client() -> ConfluenceClient:
    global confluence_client
    if not confluence_client:
        confluence_client = ConfluenceClient()
    return confluence_client

def get_jira_service() -> JiraService:
    global jira_service
    if not jira_service:
        jira_service = JiraService()
    return jira_service

# --- Confluence Tools ---

@mcp.tool()
def get_page(page_id: str) -> str:
    """Get full page details including body (storage format)."""
    try:
        c = get_confluence_client()
        result = c.get_page(page_id)
        return str(result)
    except Exception as e:
        return f"Error fetching page: {str(e)}"

@mcp.tool()
def create_page(space: str, title: str, body: str, parent_id: Optional[str] = None) -> str:
    """Create a new page in Confluence."""
    try:
        c = get_confluence_client()
        result = c.create_page(space, title, body, parent_id)
        return str(result)
    except Exception as e:
        return f"Error creating page: {str(e)}"

@mcp.tool()
def update_page(page_id: str, title: str, body: str) -> str:
    """Update an existing page in Confluence."""
    try:
        c = get_confluence_client()
        result = c.update_page(page_id, title, body)
        return str(result)
    except Exception as e:
        return f"Error updating page: {str(e)}"

@mcp.tool()
def search_pages(cql: str) -> str:
    """Search for pages using Confluence Query Language (CQL)."""
    try:
        c = get_confluence_client()
        result = c.search_pages(cql)
        return str(result)
    except Exception as e:
        return f"Error searching pages: {str(e)}"

@mcp.tool()
def get_page_id(space: str, title: str) -> str:
    """Get the ID of a page by space and title."""
    try:
        c = get_confluence_client()
        pid = c.get_page_id(space, title)
        if pid:
            return pid
        return "Page not found"
    except Exception as e:
        return f"Error identifying page: {str(e)}"

@mcp.tool()
def create_space(key: str, name: str) -> str:
    """Create a new Confluence space."""
    try:
        c = get_confluence_client()
        result = c.create_space(key, name)
        return str(result)
    except Exception as e:
        return f"Error creating space: {str(e)}"

# --- JIRA Tools ---

@mcp.tool()
def create_project(key: str, name: str) -> str:
    """Create a new JIRA Project."""
    try:
        j = get_jira_service()
        if j.create_project(key, name):
            return f"Project {name} ({key}) created successfully."
        return f"Failed to create project {name} ({key})."
    except Exception as e:
        return f"Error: {str(e)}"

@mcp.tool()
def create_issue(summary: str, description: str, issue_type: str = "Task", project_key: str = None) -> str:
    """Create a new JIRA Issue."""
    try:
        j = get_jira_service()
        key = j.create_issue(summary, description, issue_type, project_key)
        if key:
            return f"Created {issue_type}: {key}"
        return "Failed to create issue."
    except Exception as e:
        return f"Error: {str(e)}"

@mcp.tool()
def update_issue(issue_key: str, summary: str = None, description: str = None) -> str:
    """Update an issue's summary or description."""
    try:
        j = get_jira_service()
        if j.update_issue(issue_key, summary, description):
            return f"Updated {issue_key}."
        return f"Failed to update {issue_key}."
    except Exception as e:
        return f"Error: {str(e)}"

@mcp.tool()
def transition_issue(issue_key: str, status_name: str) -> str:
    """Move an issue to a new status."""
    try:
        j = get_jira_service()
        if j.transition_issue(issue_key, status_name):
            return f"Moved {issue_key} to {status_name}."
        return f"Failed to transition {issue_key}."
    except Exception as e:
        return f"Error: {str(e)}"

@mcp.tool()
def add_comment(issue_key: str, comment_text: str) -> str:
    """Add a comment to an issue."""
    try:
        j = get_jira_service()
        if j.add_comment(issue_key, comment_text):
            return f"Comment added to {issue_key}."
        return f"Failed to add comment to {issue_key}."
    except Exception as e:
        return f"Error: {str(e)}"

@mcp.tool()
def get_issue(issue_key: str) -> str:
    """Get issue details. Returns a JSON string."""
    try:
        j = get_jira_service()
        data = j.get_issue(issue_key)
        if data:
            fields = data.get("fields", {})
            summary = fields.get("summary")
            status = fields.get("status", {}).get("name")
            return json.dumps({"key": issue_key, "summary": summary, "status": status}, indent=2)
        return "Issue not found."
    except Exception as e:
        return f"Error fetching issue: {str(e)}"

@mcp.tool()
def search_tasks(jql: str) -> str:
    """Search tasks using JQL. Returns a JSON string of results."""
    try:
        j = get_jira_service()
        data = j.search_tasks(jql)
        if data:
            issues = data.get("issues", [])
            return json.dumps([{"key": i["key"], "summary": i["fields"]["summary"]} for i in issues], indent=2)
        return "No issues found or error."
    except Exception as e:
        return f"Error searching tasks: {str(e)}"

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--transport", default="stdio", choices=["stdio", "sse"])
    parser.add_argument("--host", default="0.0.0.0")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()

    if args.transport == "sse":
        import uvicorn
        print(f"Starting SSE server on {args.host}:{args.port}")
        # Note: FastMCP 0.2.0 compatibility: explicit sse_app or run(transport='sse')?
        # The 'd47e' snippet used `mcp.run(transport="sse")` but also had `mcp.settings.host` logic.
        # The 'dac5' snippet used `mcp.sse_app`.
        # I will use the pattern that allows direct uvicorn control for clarity if exposed, 
        # or rely on .run() if it supports kwargs.
        # Given 'dac5' succeeded with uvicorn.run(mcp.sse_app), I'll use that as it's explicit.
        uvicorn.run(mcp.sse_app, host=args.host, port=args.port)
    else:
        mcp.run()
