# ==================================================
# ✅ CORE UTILITY: STRING TOOLS
# Location: AgentAura/core_utils/string_tools.py
# Purpose: Common string cleaning, truncation, normalization utilities
# ==================================================

# --- Imports ---
import re


# --- 🧼 Clean and Normalize String ---
def clean_string(text: str) -> str:
    """
    Removes excessive whitespace, extra newlines, tabs.

    Args:
        text (str): Raw input string

    Returns:
        str: Cleaned and normalized string
    """
    if not text or not isinstance(text, str):
        return ""
    
    text = re.sub(r'\n{2,}', '\n', text)       # Collapse multiple newlines
    text = re.sub(r'\t+', ' ', text)           # Convert tabs to space
    text = re.sub(r' {2,}', ' ', text)         # Collapse multiple spaces
    return text.strip()


# --- ✂️ Truncate String to N Characters ---
def truncate(text: str, max_chars: int = 300) -> str:
    """
    Truncates a string to a maximum number of characters.

    Args:
        text (str): Input string
        max_chars (int): Max length allowed

    Returns:
        str: Truncated string with ellipsis if needed
    """
    if not text or not isinstance(text, str):
        return ""
    return text[:max_chars] + "..." if len(text) > max_chars else text


# --- 🪓 Split Long Text into Chunks ---
def split_chunks(text: str, max_len: int = 1000) -> list:
    """
    Splits long text into smaller chunks of max_len.

    Args:
        text (str): Raw string
        max_len (int): Maximum length of each chunk

    Returns:
        list: List of string chunks
    """
    if not text or not isinstance(text, str):
        return []

    return [text[i:i+max_len] for i in range(0, len(text), max_len)]