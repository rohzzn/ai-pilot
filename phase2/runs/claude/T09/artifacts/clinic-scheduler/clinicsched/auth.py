"""Very small role model used by the API layer."""
from __future__ import annotations

from dataclasses import dataclass

ROLES = ('admin', 'scheduler', 'nonadmin', 'readonly', 'provider')


class Forbidden(Exception):
    pass


@dataclass
class User:
    username: str
    roles_csv: str  # e.g. "scheduler,readonly"


def _roles(user: User) -> frozenset:
    """The user's roles as a set of exact names."""
    return frozenset(r.strip() for r in (user.roles_csv or '').split(',') if r.strip())


def has_role(user: User, role: str) -> bool:
    # Compare whole role names. A substring test on the CSV string treats "nonadmin" as containing "admin".
    return role in _roles(user)


def require_role(user: User, role: str) -> None:
    if not has_role(user, role):
        raise Forbidden(f'{user.username} lacks role {role}')


def can_edit_settings(user: User) -> bool:
    return has_role(user, 'admin')
