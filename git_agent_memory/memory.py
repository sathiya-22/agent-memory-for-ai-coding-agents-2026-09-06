import os
import json
import uuid
from datetime import datetime
from git import Repo, InvalidGitRepositoryError

class GitAgentMemory:
    """
    Manages persistent, versioned memory for an AI agent using a local Git repository.
    Each memory item is stored as a file, and changes are committed to Git.
    """

    def __init__(self, memory_dir: str = "_agent_memory", agent_id: str = "default_agent"):
        """
        Initializes the GitAgentMemory.

        Args:
            memory_dir (str): The directory where the Git repository for memory will be created.
                              This directory will be created if it doesn't exist.
            agent_id (str): A unique identifier for the agent using this memory.
                            Used for Git commit authorship.
        """
        self.memory_path = os.path.abspath(memory_dir)
        self.agent_id = agent_id
        self._initialize_repo()

    def _initialize_repo(self):
        """Initializes or loads the Git repository for memory."""
        if not os.path.exists(self.memory_path):
            os.makedirs(self.memory_path)
            self.repo = Repo.init(self.memory_path)
            # Initial commit to set up the repository
            self._commit("Initial memory repository setup.")
        else:
            try:
                self.repo = Repo(self.memory_path)
            except InvalidGitRepositoryError:
                # If directory exists but isn't a repo, initialize it
                self.repo = Repo.init(self.memory_path)
                self._commit("Initial memory repository setup.")

        # Ensure a .gitignore is present to ignore common non-memory files if any
        gitignore_path = os.path.join(self.memory_path, ".gitignore")
        if not os.path.exists(gitignore_path):
            with open(gitignore_path, "w") as f:
                f.write("# Ignore common IDE files, etc.\n")
                f.write(".idea/\n")
                f.write("__pycache__/\n")
                f.write("*.pyc\n")
            self._commit("Add .gitignore")

    def _commit(self, message: str):
        """Commits all staged changes to the Git repository."""
        self.repo.git.add(A=True)  # Stage all changes
        if self.repo.index.diff("HEAD"):  # Only commit if there are actual changes
            author = f"{self.agent_id} <{self.agent_id}@agent.ai>"
            self.repo.index.commit(message, author=author, committer=author)
            print(f"[{self.agent_id}] Committed memory: {message}")
        else:
            print(f"[{self.agent_id}] No changes to commit for: {message}")

    def store_memory(self, category: str, content: str, file_extension: str = "md", commit_message: str = None) -> str:
        """
        Stores a piece of memory under a given category.

        Args:
            category (str): A logical grouping for the memory (e.g., "thoughts", "decisions", "code_snippets").
                            This will become a subdirectory.
            content (str): The actual content of the memory.
            file_extension (str): The file extension for the memory file (e.g., "md", "json", "txt").
            commit_message (str, optional): The Git commit message. If None, a default message is generated.

        Returns:
            str: The path to the stored memory file relative to the memory_path.
        """
        category_path = os.path.join(self.memory_path, "memories", category)
        os.makedirs(category_path, exist_ok=True)

        memory_id = str(uuid.uuid4())
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        filename = f"{timestamp}_{memory_id}.{file_extension}"
        file_path = os.path.join(category_path, filename)

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)

        relative_file_path = os.path.relpath(file_path, self.memory_path)

        if commit_message is None:
            commit_message = f"Agent {self.agent_id} stored memory in '{category}': {filename}"
        self._commit(commit_message)
        return relative_file_path

    def retrieve_latest_memory(self, category: str, file_extension: str = "md") -> str | None:
        """
        Retrieves the latest memory from a given category.

        Args:
            category (str): The category of memory to retrieve.
            file_extension (str): The expected file extension for the memory files.

        Returns:
            str | None: The content of the latest memory file, or None if no memory found.
        """
        category_path = os.path.join(self.memory_path, "memories", category)
        if not os.path.exists(category_path):
            return None

        # List files, sort by modification time (or creation time if more robust)
        # For simplicity, we assume filename with timestamp ensures ordering
        files = [f for f in os.listdir(category_path) if f.endswith(f".{file_extension}")]
        if not files:
            return None

        # Sort files by name (assuming timestamp prefix ensures latest is last)
        files.sort()
        latest_file = os.path.join(category_path, files[-1])

        with open(latest_file, "r", encoding="utf-8") as f:
            content = f.read()
        return content

    def list_memories(self, category: str = None) -> list[str]:
        """
        Lists all memory files, optionally filtered by category.

        Args:
            category (str, optional): If provided, lists memories only from this category.

        Returns:
            list[str]: A list of relative paths to memory files.
        """
        base_path = os.path.join(self.memory_path, "memories")
        if not os.path.exists(base_path):
            return []

        memory_files = []
        if category:
            category_path = os.path.join(base_path, category)
            if os.path.exists(category_path):
                for root, _, files in os.walk(category_path):
                    for file in files:
                        memory_files.append(os.path.relpath(os.path.join(root, file), self.memory_path))
        else:
            for root, _, files in os.walk(base_path):
                for file in files:
                    memory_files.append(os.path.relpath(os.path.join(root, file), self.memory_path))
        return memory_files

    def get_commit_history(self, num_commits: int = 10) -> list[dict]:
        """
        Retrieves the Git commit history for the memory repository.

        Args:
            num_commits (int): The number of latest commits to retrieve.

        Returns:
            list[dict]: A list of dictionaries, each representing a commit with 'hash', 'author', 'date', 'message'.
        """
        history = []
        for commit in list(self.repo.iter_commits())[:num_commits]:
            history.append({
                "hash": commit.hexsha,
                "author": commit.author.name,
                "date": datetime.fromtimestamp(commit.authored_date).strftime("%Y-%m-%d %H:%M:%S"),
                "message": commit.message.strip()
            })
        return history
