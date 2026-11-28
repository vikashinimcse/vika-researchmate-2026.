
import json
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent
REPORT_DIR = BASE_DIR / "reports"
REPORT_DIR.mkdir(exist_ok=True)

AUDIT_FILE = BASE_DIR / "audit.jsonl"

# Our local research knowledge base
KNOWLEDGE = {
    "agntid": """
    AgntID is a runtime access control platform for AI agents.
    It evaluates tool calls against policy and task intent.
    It can allow, narrow, or block tool actions.
    It supports MCP-based tool access.
    """,
    "security": """
    AI agent security includes least privilege,
    tool authorization, audit logging,
    prompt injection protection and access control.
    """
}


def audit(tool, decision, reason):
    event = {
        "time": datetime.now().isoformat(),
        "tool": tool,
        "decision": decision,
        "reason": reason
    }

    with open(AUDIT_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(event) + "\n")

    print(f"[SECURITY] {tool}: {decision} - {reason}")


# Tool 1: Search local research notes
def search_notes(query):
    query = query.lower()

    for topic, content in KNOWLEDGE.items():
        if topic in query or any(
            word in content.lower() for word in query.split()
        ):
            return content

    return "No matching research notes found."


# Tool 2: Save a research report
def save_report(content):
    filename = REPORT_DIR / "research_report.txt"

    filename.write_text(content, encoding="utf-8")

    return f"Report saved successfully: {filename}"


# Security policy before tool execution
def execute_tool(tool_name, user_task, arguments=None):
    arguments = arguments or {}

    task = user_task.lower()

    if tool_name == "search_notes":
        if not any(word in task for word in
                   ["research", "search", "find", "summarize"]):
            audit(tool_name, "DENIED", "Task does not justify searching")
            return "Access denied."

        audit(tool_name, "ALLOWED", "Research task permits searching")
        return search_notes(arguments.get("query", ""))

    elif tool_name == "save_report":
        if "report" not in task or not any(
            word in task for word in ["save", "create", "write"]
        ):
            audit(tool_name, "DENIED", "No report creation intent")
            return "Access denied."

        audit(tool_name, "ALLOWED", "Report creation requested")
        return save_report(arguments.get("content", ""))

    else:
        audit(tool_name, "DENIED", "Unknown or unauthorized tool")
        return "Access denied: unauthorized tool."


# Simple task-oriented agent
def run_agent():
    print("\n================================")
    print("       RESEARCHMATE AI")
    print("   Secure Research Assistant")
    print("================================")

    user_task = input("\nEnter your task: ")

    if any(word in user_task.lower() for word in
           ["research", "search", "find", "summarize"]):

        result = execute_tool(
            "search_notes",
            user_task,
            {"query": user_task}
        )

        print("\nResearch result:\n", result)

        if "report" in user_task.lower():
            save_result = execute_tool(
                "save_report",
                user_task,
                {"content": result}
            )
            print("\n", save_result)

    else:
        print("\nI cannot identify an authorized research task.")
        audit("task_router", "DENIED", "Unrecognized task")

    print("\nAgent execution completed.")


if __name__ == "__main__":
    run_agent()
