def validate_string_is_not_empty(value: str | None) -> str | None:
    """
    Checks if value without whitespaces is not empty.
    """
    if value is None:
        return value

    if not isinstance(value, str):
        raise ValueError("Input must be string")

    if not len(value.strip()):
        return None
        # raise ValueError("Input can't be empty")
    return value
