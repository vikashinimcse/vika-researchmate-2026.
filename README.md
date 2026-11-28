# ResearchMate AI – Secure Research Assistant

### A Python-Based AI Agent Security Prototype

## 1. Project Overview

ResearchMate AI is a Python-based secure research assistant prototype designed to demonstrate how tool authorization and access control can improve the security of AI agents.

AI agents often interact with external tools to search information, generate reports, and perform tasks. Without proper authorization, unauthorized or unintended tool calls can create security risks.

ResearchMate AI addresses this challenge by implementing a basic policy-based authorization layer that evaluates user intent before allowing an agent to execute specific tools.

The prototype demonstrates authorized tool execution, denied operations, and security audit logging.

## 2. Problem Statement

AI agents can interact with multiple tools and resources. If these tools are not properly controlled, an agent may perform actions beyond the user's intended request.

Some potential risks include:

- Unauthorized tool execution.
- Unintended report creation.
- Access to restricted operations.
- Lack of visibility into tool execution decisions.
- Difficulty tracking security-related events.

A security mechanism is needed to verify whether a requested action is appropriate before executing it.

## 3. Proposed Solution

ResearchMate AI introduces a lightweight authorization mechanism that checks tool requests against the user's task.

The system uses predefined policies to determine whether a tool call should be:

- **ALLOW:** The requested tool action is permitted.
- **DENY:** The requested action is not authorized.

Every decision is recorded in an audit log for transparency and review.

## 4. Key Features

- **Tool Authorization:** Checks whether a requested tool is permitted.
- **Task-Based Access Control:** Evaluates the user's task before executing a tool.
- **Unauthorized Action Blocking:** Blocks unknown or unauthorized tools.
- **Audit Logging:** Records security decisions with timestamps.
- **Research Assistance:** Searches locally defined research notes.
- **Report Generation:** Creates a research report when the request meets the configured policy.
- **Security Testing:** Includes automated tests for authorized and unauthorized actions.

## 5. System Architecture

The prototype follows this execution flow:

User Request → Task Evaluation → Authorization Policy → Tool Execution → Audit Logging → Result

### Main Components

1. **User Interface:** Accepts a task from the user through the terminal.
2. **Task Router:** Identifies the requested task.
3. **Authorization Engine:** Checks whether the requested tool is permitted.
4. **Tool Execution:** Executes authorized research or report operations.
5. **Audit Logger:** Records ALLOW and DENY decisions.
6. **Report Module:** Stores generated research reports.

## 6. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Data Format | JSON |
| Audit Logging | JSON Lines (JSONL) |
| File Handling | Python pathlib |
| Testing | Python assertions |
| Development Environment | Visual Studio Code / Terminal |

## 7. Project Structure

```text
ResearchMateAI/
│
├── agent.py
├── security_test.py
├── audit.jsonl
├── ResearchMateAI_Final.zip
│
└── reports/
    └── research_report.txt
```

## 8. Security Testing

The prototype includes three basic security tests.

| Test Case | Expected Result | Status |
|---|---|---|
| Authorized research request | ALLOW | PASSED |
| Unauthorized report creation | DENY | PASSED |
| Unknown tool execution | DENY | PASSED |

All three implemented tests passed during local testing.

## 9. Sample Security Decisions

```text
[SECURITY] search_notes: ALLOWED
- Research task permits searching

[SECURITY] save_report: DENIED
- No report creation intent

[SECURITY] delete_files: DENIED
- Unknown or unauthorized tool
```

## 10. Audit Logging

The system stores security decisions in `audit.jsonl`.

Each log entry contains:

- Timestamp
- Tool name
- Authorization decision
- Reason for the decision

This provides a simple record of tool authorization activity.

## 11. How to Run the Project

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate into the project

```bash
cd ResearchMateAI
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### Step 5: Run the application

```bash
python agent.py
```

Example task:

```text
Research AgntID security and create report
```

### Step 6: Run security tests

```bash
python security_test.py
```

Expected output:

```text
ALL 3 SECURITY TESTS PASSED!
```

## 12. Limitations

This submission is an early-stage local prototype. Its authorization mechanism currently uses predefined keyword-based policies.

It does not currently include:

- Direct integration with the AgntID runtime.
- An actual MCP proxy connection.
- LLM-based task understanding.
- Advanced prompt-injection detection.
- Production-grade identity or permission management.

The local ALLOW/DENY results should not be interpreted as verified AgntID runtime decisions.

## 13. Future Enhancements

- Integrate the application with the actual AgntID runtime.
- Implement MCP-based tool authorization.
- Introduce more detailed policy rules.
- Add stronger input validation and security testing.
- Develop a web-based monitoring dashboard.
- Improve audit logging and security analysis.
- Support additional research and productivity tools.

## 14. Conclusion

ResearchMate AI demonstrates a basic approach to improving AI agent security through task-based tool authorization, restricted tool execution, and audit logging.

The prototype highlights the importance of evaluating tool requests before execution and maintaining visibility into security decisions.

It provides a foundation for future development involving runtime access control and secure AI agent tool integration.

---

**Project:** ResearchMate AI – Secure Research Assistant  
**Challenge:** AgntID Agent Security Challenge  
**Category:** AI Agent Security  
**Language:** Python  
**Developer:** Individual Participant
