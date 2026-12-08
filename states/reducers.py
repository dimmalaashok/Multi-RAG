RESET = {"__reset__": True}


def add_or_reset(current, update):
    """Append new items, or start over when the update begins with RESET."""
    current = current or []
    update = update or []

    if update and update[0] == RESET:
        return update[1:]

    return current + update