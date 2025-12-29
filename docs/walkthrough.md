# Unified MCP Server Walkthrough

I have successfully consolidated the Confluence and JIRA MCP servers into a single unified server.

## Changes
- **New Project Structure**:
  - `src/clients/`: Contains client libraries for Confluence and JIRA.
  - `src/server.py`: The unified FastMCP server.
- **Dependencies**: Added `atlassian-python-api` to `requirements.txt`.
- **Server Logic**: Re-implemented JIRA tools using `atlassian-python-api` to match Confluence client pattern.

## Verification Results

### Tool Registration
The server successfully initializes and registers all expected tools:

**Confluence Tools**
- `get_page`
- `create_page`
- `update_page`
- `search_pages`
- `get_page_id`
- `create_space`

**JIRA Tools**
- `create_project`
- `create_issue`
- `update_issue`
- `transition_issue`
- `add_comment`
- `get_issue`
- `search_tasks`

### How to Run
1.  **Install Dependencies**:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```
2.  **Run Server**:
    - **Stdio (default)**:
      ```bash
      python -m src.server
      ```
    - **SSE (port 8000)**:
      ```bash
      python -m src.server --transport sse --port 8000
      ```
