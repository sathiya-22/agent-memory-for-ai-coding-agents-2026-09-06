# Git-Agent-Memory: Versioned Memory for AI Coding Agents

## The Problem
AI coding agents often struggle with persistent memory. They need to remember past interactions, code changes, and learned patterns across sessions to be truly effective in complex development workflows. Existing solutions are often ad-hoc, lack versioning, and don't integrate naturally with developer tools like Git. This leads to agents "forgetting" context, making repetitive mistakes, and hindering reproducibility.

## Why this Project Shape (Python Package + Git)
This prototype is a Python package because Python is a dominant language in the AI agent ecosystem. It provides a simple, yet powerful, API for agents to store and retrieve memories. The core innovation is its integration with Git. By treating agent memories as versioned files within a Git repository, we leverage Git's robust version control, branching, and collaboration features. This allows memories to be:
- **Persistent:** Stored on disk, not just in RAM.
- **Versioned:** Tracked over time, allowing agents (or developers) to revert to previous states.
- **Reproducible:** An agent can be "reset" to a specific memory state.
- **Auditable:** Developers can inspect what an agent "remembers."
- **Collaborative:** Memories can be shared and synchronized via standard Git remotes.

This approach effectively treats the agent's memory as a codebase itself, making it a natural fit for developers already using Git for their projects.

## Setup and Usage (Zero API Keys Required)

1.  **Clone the repository:**
    ```bash
    git clone <this-repo-url>
    cd <this-repo-directory>
    ```

2.  **Install the package:**
    ```bash
    pip install .
    ```

3.  **Run the example:**
    The `example_agent.py` script demonstrates how an AI coding agent would use `GitAgentMemory`. It simulates an agent performing a task, storing its "thoughts" and "decisions" as memories, and then retrieving them. The memory is stored in a `_agent_memory` Git repository within the current working directory.

    ```bash
    python example_agent.py
    ```

    After running, you can inspect the `_agent_memory` directory:
    ```bash
    cd _agent_memory
    git log --oneline
    ls
    cat memories/initial_thought.md
    cat memories/decision_on_file_A.json
    ```
    You will see the versioned memory files and their commit history.

## Optional Real-LLM Adapter
This project focuses purely on the memory infrastructure and does not involve direct LLM calls. Therefore, no LLM adapter is provided or needed. The memory system is designed to store *any* data an agent generates, regardless of whether it came from an LLM, a tool, or internal reasoning.
