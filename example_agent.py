import os
import shutil
from git_agent_memory import GitAgentMemory

# Define a temporary directory for the agent's memory for this example
MEMORY_DIR = "_agent_memory"

def cleanup_memory_dir():
    """Removes the memory directory for a clean run."""
    if os.path.exists(MEMORY_DIR):
        print(f"Cleaning up existing memory directory: {MEMORY_DIR}")
        shutil.rmtree(MEMORY_DIR)

def main():
    cleanup_memory_dir()

    print("--- Simulating Agent Session 1 ---")
    agent_name = "CodeReviewAgent"
    agent_memory = GitAgentMemory(memory_dir=MEMORY_DIR, agent_id=agent_name)

    # Agent performs an initial thought process
    initial_thought = "Initial analysis of the 'feature_X' branch. Focus on security vulnerabilities and code style."
    agent_memory.store_memory("thoughts", initial_thought, file_extension="md",
                              commit_message="Agent's initial thought on feature_X review.")
    print(f"Stored initial thought.")

    # Agent makes a decision based on some (simulated) input
    decision_content = {
        "action": "review_file",
        "file": "src/feature_X/main.py",
        "priority": "high",
        "reason": "Contains sensitive data handling logic."
    }
    agent_memory.store_memory("decisions", json.dumps(decision_content, indent=2), file_extension="json",
                              commit_message="Agent decided to review main.py first.")
    print(f"Stored decision to review main.py.")

    # Agent generates a code snippet or a fix suggestion
    code_snippet = """
def sanitize_input(data: str) -> str:
    \"\"\"Sanitizes user input to prevent XSS/SQL injection.\"\"\"
    return data.replace('<', '&lt;').replace('>', '&gt;') # Basic example
"""
    agent_memory.store_memory("code_suggestions", code_snippet, file_extension="py",
                              commit_message="Agent suggested a sanitization function.")
    print(f"Stored a code suggestion.")

    print("\n--- Agent Session 1 Memories ---")
    print(f"Latest thought: \n{agent_memory.retrieve_latest_memory('thoughts')}\n")
    print(f"Latest decision: \n{agent_memory.retrieve_latest_memory('decisions', 'json')}\n")
    print(f"All memory files: {agent_memory.list_memories()}\n")
    print("Git Commit History (last 3 commits):")
    for commit in agent_memory.get_commit_history(num_commits=3):
        print(f"- {commit['hash'][:7]} by {commit['author']}: {commit['message']}")

    print("\n--- Simulating Agent Session 2 (New Session, Same Agent) ---")
    # In a real scenario, the agent would re-initialize and load its memory
    # We simulate this by creating a new GitAgentMemory instance pointing to the same directory
    agent_memory_session2 = GitAgentMemory(memory_dir=MEMORY_DIR, agent_id=agent_name)

    print(f"Agent in Session 2 retrieves its latest thought:\n{agent_memory_session2.retrieve_latest_memory('thoughts')}\n")

    # Agent continues its work, stores another memory
    new_thought = "After reviewing main.py, I found a potential buffer overflow in the data deserialization. Need to suggest a fix."
    agent_memory_session2.store_memory("thoughts", new_thought, file_extension="md",
                                       commit_message="Agent identified buffer overflow in main.py.")
    print(f"Stored new thought in Session 2.")

    print("\n--- Agent Session 2 Memories (including new ones) ---")
    print(f"Latest thought: \n{agent_memory_session2.retrieve_latest_memory('thoughts')}\n")
    print(f"All memory files: {agent_memory_session2.list_memories()}\n")
    print("Git Commit History (last 5 commits):")
    for commit in agent_memory_session2.get_commit_history(num_commits=5):
        print(f"- {commit['hash'][:7]} by {commit['author']}: {commit['message']}")

    print("\n--- Demonstrating another agent using its own memory ---")
    another_agent_memory_dir = "_another_agent_memory"
    if os.path.exists(another_agent_memory_dir):
        shutil.rmtree(another_agent_memory_dir)

    another_agent = GitAgentMemory(memory_dir=another_agent_memory_dir, agent_id="TestWriterAgent")
    another_agent.store_memory("plan", "Plan to write unit tests for the new sanitization function.", file_extension="md")
    print(f"TestWriterAgent stored its plan.")
    print(f"TestWriterAgent's latest plan: {another_agent.retrieve_latest_memory('plan')}")

    cleanup_memory_dir()
    if os.path.exists(another_agent_memory_dir):
        shutil.rmtree(another_agent_memory_dir)


if __name__ == "__main__":
    import json
    main()
