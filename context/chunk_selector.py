# ==================================================
# ✅ CONTEXT UTILITY: CHUNK SELECTOR
# Location: AgentAura/context/chunk_selector.py
# Purpose: Select relevant input/memory/context chunks based on keyword/task
# ==================================================

# --- Imports ---
import re
from difflib import SequenceMatcher


# --- 🔍 Similarity Matcher ---
def _similarity(a: str, b: str) -> float:
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()


# --- 🧠 Chunk Selector ---
def select_relevant_chunks(task: str, chunks: list, top_k: int = 3, min_score: float = 0.3) -> list:
    """
    Select the most relevant chunks based on semantic similarity to the task.

    Args:
        task (str): The task or goal the agent is solving
        chunks (list): A list of candidate memory/context chunks (strings)
        top_k (int): Number of top relevant chunks to return
        min_score (float): Minimum similarity threshold (0–1.0)

    Returns:
        list: Top-K relevant chunks sorted by relevance
    """

    if not task or not chunks:
        return []

    scored = []
    for chunk in chunks:
        score = _similarity(task, chunk)
        if score >= min_score:
            scored.append((chunk, score))

    # Sort by highest similarity
    scored.sort(key=lambda x: x[1], reverse=True)
    top_chunks = [c[0] for c in scored[:top_k]]

    return top_chunks