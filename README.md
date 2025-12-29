# Unified Atlassian MCP Server

This project consolidates Confluence and JIRA capabilities into a single Model Context Protocol (MCP) server.

## Features

### Confluence
- `get_page`: Retrieve page content.
- `create_page`: Create new pages.
- `update_page`: Update existing pages.
- `search_pages`: Search using CQL.
- `get_page_id`: Lookup page IDs.
- `create_space`: Create new spaces.

### JIRA
- `create_project`: Create JIRA projects.
- `create_issue`: Create issues (Tasks, Stories, etc.).
- `update_issue`: Update issue summaries and descriptions.
- `transition_issue`: Move issues through workflow statuses.
- `add_comment`: Add comments to issues.
- `get_issue`: Retrieve issue details.
- `search_tasks`: Search using JQL.

## Installation

1.  **Prerequisites**: Python 3.10+
2.  **Setup Virtual Environment**:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```
3.  **Environment Variables**:
    Create a `.env` file with the following:
    ```ini
    CONFLUENCE_URL=https://your-domain.atlassian.net/wiki
    CONFLUENCE_USERNAME=your-email@example.com
    CONFLUENCE_API_TOKEN=your-api-token
    JIRA_URL=https://your-domain.atlassian.net
    JIRA_USERNAME=your-email@example.com
    JIRA_API_TOKEN=your-api-token
    ```

## Usage

### Stdio Mode (Default)
Run the server to communicate via standard input/output (suitable for agent integration):
```bash
python -m src.server
```

### SSE Mode (Remote Access)
Run the server to expose a Server-Sent Events endpoint:
```bash
python -m src.server --transport sse --host 0.0.0.0 --port 8000
```
