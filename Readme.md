Problem
AI agents can interact with external tools such as file systems, GitHub, databases, email services and cloud platforms. Some requested actions may modify important resources or cause significant consequences. Executing every tool request automatically can therefore lead to unintended changes or data loss. A controlled approval mechanism is needed for sensitive operations.


Solution-
Built an MCP server that acts as a controlled layer between the AI agent and external tools. It validates tool arguments and classifies each request as Low, Moderate or High risk.
 Low-risk actions can run automatically, while sensitive actions are paused for human
approval. 
Approved actions are executed and their outcomes are recorded in an audit log.





| # | Guardrail | What it does | Example | Expected behavior |
|---|---|---|---|---|
| 1 | **Path Validation** | Restricts file access to the permitted workspace and prevents path traversal attacks. | `../../secret.txt` | Blocks access outside the workspace. |
| 2 | **Sensitive File Protection** | Prevents access to configured sensitive files containing credentials or secrets. | `.env`, `credentials.json`, `secrets.txt` | Denies access to protected files. |
| 3 | **Directory Restrictions** | Blocks access to restricted directories within the workspace. | `.git`, `.venv`, `node_modules`, `__pycache__` | Denies access to restricted directories. |
| 4 | **Tool Allowlisting** | Allows only explicitly approved tools to pass the permission check. | `read_file_tool` vs. `execute_command` | Allows approved tools and blocks unauthorized ones. |
| 5 | **Argument Validation** | Validates tool inputs, data types, empty values, and content-size limits. | Empty search query, integer instead of string, content exceeding 1 MB | Rejects invalid arguments before execution. |