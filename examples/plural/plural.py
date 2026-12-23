def get_text(count: int, one: str, many: str) -> str:
    """
    Get the number with the word for one or for many.
    """
    if count > 1:
        return f"{count} {many}"
    return f"{count} {one}"
