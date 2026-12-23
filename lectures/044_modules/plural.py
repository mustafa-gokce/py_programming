def get_text(count: int, one: str, many: str) -> str:
    """
    Get the number with the word for one or for many.
    """
    if count > 1:
        return f"{count} {many}"

    # expose the text with the word for one
    return f"{count} {one}"
