# -*- coding: utf-8 -*-
"""방명록: 쓰기·읽기·비밀글·답글 (AC-1~4).

비밀글은 홈피 주인과 작성자만 열람 가능.
"""
import time
from dataclasses import dataclass


@dataclass
class GuestEntry:
    entry_id: str
    hompy_owner: str
    writer: str
    message: str
    secret: bool = False
    reply: str = ""
    created_at: float = 0.0


@dataclass
class GuestbookResult:
    status: str        # written | replied | rejected
    reason: str = ""
    entry: GuestEntry = None


class GuestbookService:
    def __init__(self, *, clock=None):
        self._clock = clock or time.time
        self._entries: dict[str, GuestEntry] = {}

    def write(self, hompy_owner: str, writer: str, message: str,
              *, secret: bool = False) -> GuestbookResult:
        if not message.strip():
            return GuestbookResult("rejected", "내용을 입력해야 합니다")
        if len(message) > 200:
            return GuestbookResult("rejected", "방명록은 200자 이내로 입력해야 합니다")
        entry_id = f"entry_{len(self._entries) + 1}"
        entry = GuestEntry(
            entry_id=entry_id, hompy_owner=hompy_owner, writer=writer,
            message=message, secret=secret, created_at=self._clock(),
        )
        self._entries[entry_id] = entry
        return GuestbookResult("written", entry=entry)

    def read(self, hompy_owner: str, viewer: str) -> list[GuestEntry]:
        """비밀글: 홈피 주인 또는 작성자만 열람 가능."""
        return [
            e for e in self._entries.values()
            if e.hompy_owner == hompy_owner
            and (not e.secret or viewer == hompy_owner or viewer == e.writer)
        ]

    def reply(self, entry_id: str, requester: str, text: str) -> GuestbookResult:
        """답글: 홈피 주인만 달 수 있다."""
        entry = self._entries.get(entry_id)
        if entry is None:
            return GuestbookResult("rejected", "존재하지 않는 방명록입니다")
        if requester != entry.hompy_owner:
            return GuestbookResult("rejected", "홈피 주인만 답글을 달 수 있습니다")
        entry.reply = text
        return GuestbookResult("replied", entry=entry)
