from __future__ import annotations

from typing import Any


def find_user(users: dict[int, dict[str, Any]], user_id: int) -> dict[str, Any] | None:
    """Return the user record for ``user_id``, or ``None`` if not found."""
    return users.get(user_id)


def fetch_order_batch(cur: Any, user_ids: list[int]) -> list[Any]:
    """Fetch orders for a batch of users using a parameterized query."""
    if not user_ids:
        return []
    placeholders = ", ".join(["%s"] * len(user_ids))
    cur.execute(f"SELECT id, total FROM orders WHERE user_id IN ({placeholders})", tuple(user_ids))
    return list(cur.fetchall())
