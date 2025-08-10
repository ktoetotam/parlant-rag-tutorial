"""
Letter counter module - counts letters in a string and returns the counts.
"""

from collections import Counter
from typing import Dict, Optional, Annotated
from parlant.sdk import tool, ToolContext, ToolResult, ToolParameterOptions


def count_letters(text: str, case_sensitive: bool = False) -> Dict[str, int]:
    """
    Count the frequency of letters in a string.
    
    Args:
        text (str): The input string to count letters from
        case_sensitive (bool): Whether to treat uppercase and lowercase letters differently
    
    Returns:
        Dict[str, int]: A dictionary with letters as keys and their counts as values
    
    Example:
        >>> count_letters("Hello World")
        {'h': 1, 'e': 1, 'l': 3, 'o': 2, 'w': 1, 'r': 1, 'd': 1}
        
        >>> count_letters("Hello World", case_sensitive=True)
        {'H': 1, 'e': 1, 'l': 3, 'o': 2, 'W': 1, 'r': 1, 'd': 1}
    """
    if not case_sensitive:
        text = text.lower()
    
    # Filter only alphabetic characters
    letters_only = [char for char in text if char.isalpha()]
    
    # Count the letters
    letter_counts = Counter(letters_only)
    
    return dict(letter_counts)


def count_all_characters(text: str, case_sensitive: bool = False) -> Dict[str, int]:
    """
    Count the frequency of all characters in a string (including spaces, punctuation, etc.).
    
    Args:
        text (str): The input string to count characters from
        case_sensitive (bool): Whether to treat uppercase and lowercase letters differently
    
    Returns:
        Dict[str, int]: A dictionary with characters as keys and their counts as values
    
    Example:
        >>> count_all_characters("Hello, World!")
        {'h': 1, 'e': 1, 'l': 3, 'o': 2, ',': 1, ' ': 1, 'w': 1, 'r': 1, 'd': 1, '!': 1}
    """
    if not case_sensitive:
        text = text.lower()
    
    char_counts = Counter(text)
    
    return dict(char_counts)


def display_letter_counts(text: str, case_sensitive: bool = False) -> None:
    """
    Display the letter counts in a formatted way.
    
    Args:
        text (str): The input string to count letters from
        case_sensitive (bool): Whether to treat uppercase and lowercase letters differently
    """
    counts = count_letters(text, case_sensitive)
    
    print(f"Letter counts for: '{text}'")
    print("-" * 40)
    
    if not counts:
        print("No letters found in the string.")
        return
    
    # Sort by letter for consistent output
    for letter in sorted(counts.keys()):
        print(f"'{letter}': {counts[letter]}")
    
    print(f"\nTotal unique letters: {len(counts)}")
    print(f"Total letter count: {sum(counts.values())}")


@tool
async def count_letters_tool(
    context: ToolContext,
    text: Annotated[
        Optional[str],
        ToolParameterOptions(
            source="customer",
            description="Text to count letters in",
            significance="The string that needs letter counting"
        )
    ] = None,
    case_sensitive: bool = False,
    include_all_chars: bool = False,
) -> ToolResult:
    """
    Tool to count letters in a text string provided by the user.
    
    Args:
        context: Tool context from Parlant
        text: The text string to count letters in
        case_sensitive: Whether to treat uppercase and lowercase letters differently
        include_all_chars: Whether to count all characters or just letters
    
    Returns:
        ToolResult with letter counts and statistics
    """
    if not text:
        return ToolResult(
            data={
                "letter_counts": {},
                "total_letters": 0,
                "unique_letters": 0,
                "notice": "Please provide some text to count letters in."
            }
        )
    
    if not text.strip():
        return ToolResult(
            data={
                "letter_counts": {},
                "total_letters": 0,
                "unique_letters": 0,
                "notice": "The provided text is empty or contains only whitespace."
            }
        )
    
    # Choose the appropriate counting function
    if include_all_chars:
        letter_counts = count_all_characters(text, case_sensitive)
        count_type = "all characters"
    else:
        letter_counts = count_letters(text, case_sensitive)
        count_type = "letters only"
    
    total_count = sum(letter_counts.values())
    unique_count = len(letter_counts)
    
    # Create a formatted summary
    if letter_counts:
        # Sort by frequency (descending) for better readability
        sorted_counts = sorted(letter_counts.items(), key=lambda x: x[1], reverse=True)
        formatted_counts = "\n".join([f"'{char}': {count}" for char, count in sorted_counts])
        
        summary = f"**Letter Count Analysis for:** '{text}'\n\n"
        summary += f"**Count Type:** {count_type}\n"
        summary += f"**Case Sensitive:** {'Yes' if case_sensitive else 'No'}\n\n"
        summary += f"**Results:**\n{formatted_counts}\n\n"
        summary += f"**Summary:**\n"
        summary += f"- Total unique {count_type}: {unique_count}\n"
        summary += f"- Total character count: {total_count}"
    else:
        summary = f"No {'characters' if include_all_chars else 'letters'} found in the text."
    
    return ToolResult(
        data={
            "input_text": text,
            "letter_counts": letter_counts,
            "total_letters": total_count,
            "unique_letters": unique_count,
            "case_sensitive": case_sensitive,
            "include_all_chars": include_all_chars,
            "count_type": count_type,
            "formatted_summary": summary
        }
    )


# Export the tool
TOOLS = [count_letters_tool]