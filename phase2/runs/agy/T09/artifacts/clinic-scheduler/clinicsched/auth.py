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


def has_role(user: User, role: str) -> bool:
    roles = {r.strip() for r in user.roles_csv.split(',') if r.strip()}
    return role in roles


def require_role(user: User, role: str) -> None:
    if not has_role(user, role):
        raise Forbidden(f'{user.username} lacks role {role}')


def can_edit_settings(user: User) -> bool:
    return has_role(user, 'admin')
