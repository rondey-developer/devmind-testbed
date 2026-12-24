def can_edit(role: str) -> bool:
    """True only for the admin and editor roles."""
    return role in ("admin", "editor")
