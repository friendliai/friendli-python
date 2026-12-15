# Copyright (c) 2025-present, FriendliAI Corp. All rights reserved.

"""Friendli Python SDK."""

from __future__ import annotations

from friendli.core.sdk import AsyncFriendliCore, SyncFriendliCore


class SyncFriendli(SyncFriendliCore):
    """Friendli Python SDK (synchronous).

    Subclasses the generated, sync/async-split core so that every namespace
    (`serverless`, `container`, `dedicated`, `cost`, `usage`, ...) and every
    operation is inherited automatically.
    """

    @property
    def core(self) -> "SyncFriendli":
        """Return the underlying core SDK (this instance)."""
        return self


class AsyncFriendli(AsyncFriendliCore):
    """Friendli Python SDK (asynchronous).

    See `SyncFriendli`; this is its asynchronous counterpart.
    """

    @property
    def core(self) -> "AsyncFriendli":
        """Return the underlying core SDK (this instance)."""
        return self
