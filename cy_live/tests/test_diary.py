# -*- coding: utf-8 -*-
"""다이어리: AC-1~5 검증."""


def test_diary_write_success(diary):
    """AC-1: 글 작성 → post_id 반환."""
    r = diary.write("cy_user", "오늘의 일기", "맑은 날씨였다")
    assert r.status == "created"
    assert r.post.post_id == "post_1"


def test_diary_private_hidden_from_others(diary):
    """AC-2: 비공개 글은 주인 외 열람 불가."""
    diary.write("cy_user", "비밀 일기", "아무도 모르는 이야기", private=True)
    assert len(diary.get_posts("cy_user", viewer="cy_user")) == 1
    assert len(diary.get_posts("cy_user", viewer="visitor")) == 0


def test_diary_comment(diary):
    """AC-3: 댓글 작성 → comments 배열에 추가."""
    r = diary.write("cy_user", "공개 글", "댓글 달아주세요")
    cr = diary.add_comment(r.post.post_id, "friend", "잘 읽었어요!")
    assert cr.status == "created"
    assert cr.post.comments[0]["commenter"] == "friend"


def test_diary_idempotent(diary):
    """AC-4: 동일 요청 재시도 → replay=True, 글 수 1."""
    r1 = diary.write("cy_user", "중복 테스트", "같은 내용")
    r2 = diary.write("cy_user", "중복 테스트", "같은 내용")
    assert r1.post.idempotency_key == r2.post.idempotency_key
    assert r2.replay is True
    assert len(diary._posts) == 1


def test_diary_delete(diary):
    """AC-5: 주인 삭제 성공 / 타인 삭제 rejected."""
    r = diary.write("cy_user", "삭제될 글", "곧 사라질 내용")
    post_id = r.post.post_id
    assert diary.delete(post_id, "intruder").status == "rejected"
    assert diary.delete(post_id, "cy_user").status == "deleted"
    assert post_id not in diary._posts


def test_diary_empty_title_rejected(diary):
    r = diary.write("cy_user", "   ", "내용")
    assert r.status == "rejected"
