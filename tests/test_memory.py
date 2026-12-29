import os
import shutil
import tempfile
import pytest
from git_agent_memory import GitAgentMemory

@pytest.fixture
def temp_memory_dir():
    dir_path = tempfile.mkdtemp()
    yield dir_path
    if os.path.exists(dir_path):
        shutil.rmtree(dir_path)

def test_initialization(temp_memory_dir):
    memory = GitAgentMemory(memory_dir=temp_memory_dir, agent_id="TestAgent")
    assert os.path.exists(temp_memory_dir)
    assert memory.agent_id == "TestAgent"
    commit_history = memory.get_commit_history()
    assert len(commit_history) > 0

def test_store_and_retrieve_memory(temp_memory_dir):
    memory = GitAgentMemory(memory_dir=temp_memory_dir, agent_id="TestAgent")
    category = "thoughts"
    content = "Hello, world! This is a test thought."
    
    relative_path = memory.store_memory(category, content, file_extension="md", commit_message="Store test thought")
    assert relative_path is not None
    assert "thoughts" in relative_path

    latest = memory.retrieve_latest_memory(category, file_extension="md")
    assert latest == content

def test_list_memories(temp_memory_dir):
    memory = GitAgentMemory(memory_dir=temp_memory_dir, agent_id="TestAgent")
    memory.store_memory("thoughts", "Thought 1", file_extension="md")
    memory.store_memory("decisions", "Decision 1", file_extension="json")

    all_mems = memory.list_memories()
    assert len(all_mems) == 2

    thought_mems = memory.list_memories(category="thoughts")
    assert len(thought_mems) == 1
    assert "thoughts" in thought_mems[0]

def test_commit_history(temp_memory_dir):
    memory = GitAgentMemory(memory_dir=temp_memory_dir, agent_id="HistoryAgent")
    memory.store_memory("notes", "Note A", commit_message="Add Note A")
    memory.store_memory("notes", "Note B", commit_message="Add Note B")

    history = memory.get_commit_history(num_commits=5)
    messages = [c["message"] for c in history]
    assert any("Add Note A" in m for m in messages)
    assert any("Add Note B" in m for m in messages)
    assert any("HistoryAgent" in c["author"] for c in history)
