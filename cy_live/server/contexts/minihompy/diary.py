# -*- coding: utf-8 -*-
"""다이어리: 글 작성·조회·댓글·비공개·멱등·삭제 (AC-1~5).

clock 주입으로 결정적 테스트 가능.
"""
import time
from dataclasses import dataclass, field, replace

from server.shared.idem import IdempotencyStore, idempotency_key


@dataclass
class DiaryPost:
    post_id: str
    owner: str
    title: str
    content: str
    private: bool = False
    comments: list = field(default_factory=list)
    created_at: float = 0.0
    idempotency_key: str = ""
    replay: bool = False


@dataclass
class DiaryResult:
    status: str          # created | deleted | rejected
    reason: str = ""
    post: DiaryPost = None
    replay: bool = False


class DiaryService:
    def __init__(self, *, idem=None, clock=None):
        self._idem = idem or IdempotencyStore()
        self._clock = clock or time.time
        self._posts: dict[str, DiaryPost] = {}

    def write(self, owner: str, title: str, content: str,
              *, private: bool = False, idem_key: str = None) -> DiaryResult:
        if not title.strip():
            return DiaryResult("rejected", "제목을 입력해야 합니다")
        if len(content) > 2000:
            return DiaryResult("rejected", "내용이 2000자를 초과합니다")

        key = idem_key or idempotency_key({"owner": owner, "title": title, "content": content})

        def _create():
            post_id = f"post_{len(self._posts) + 1}"
            post = DiaryPost(
                post_id=post_id, owner=owner, title=title, content=content,
                private=private, created_at=self._clock(), idempotency_key=key,
            )
            self._posts[post_id] = post
            return DiaryResult("created", post=post, replay=False)

        result, replayed = self._idem.issue_once(key, _create)
        return replace(result, replay=replayed)

    def get_posts(self, owner: str, viewer: str) -> list[DiaryPost]:
        """viewer가 owner가 아니면 비공개 글 제외."""
        return [
            p for p in self._posts.values()
            if p.owner == owner and (not p.private or viewer == owner)
        ]

    def add_comment(self, post_id: str, commenter: str, text: str) -> DiaryResult:
        post = self._posts.get(post_id)
        if post is None:
            return DiaryResult("rejected", "존재하지 않는 글입니다")
        post.comments.append({"commenter": commenter, "text": text, "at": self._clock()})
        return DiaryResult("created", post=post)

    def delete(self, post_id: str, requester: str) -> DiaryResult:
        post = self._posts.get(post_id)
        if post is None:
            return DiaryResult("rejected", "존재하지 않는 글입니다")
        if post.owner != requester:
            return DiaryResult("rejected", "글 주인만 삭제할 수 있습니다")
        del self._posts[post_id]
        return DiaryResult("deleted")
