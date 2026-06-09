# -*- coding: utf-8 -*-
"""방명록: AC-1~4 검증."""


def test_guestbook_write(guestbook):
    """AC-1: 방명록 쓰기 → status=written."""
    r = guestbook.write("cy_user", "friend", "안녕하세요!")
    assert r.status == "written"
    assert r.entry.writer == "friend"


def test_guestbook_read(guestbook):
    """AC-2: 방명록 읽기 → 공개 항목 전체."""
    guestbook.write("cy_user", "friend1", "첫 방명록")
    guestbook.write("cy_user", "friend2", "두 번째 방명록")
    assert len(guestbook.read("cy_user", viewer="cy_user")) == 2


def test_guestbook_secret_visibility(guestbook):
    """AC-3: 비밀글 → 주인·작성자만 열람."""
    guestbook.write("cy_user", "secret_fan", "비밀이에요", secret=True)
    assert len(guestbook.read("cy_user", viewer="cy_user")) == 1
    assert len(guestbook.read("cy_user", viewer="secret_fan")) == 1
    assert len(guestbook.read("cy_user", viewer="stranger")) == 0


def test_guestbook_reply(guestbook):
    """AC-4: 답글 → 홈피 주인만 가능."""
    r = guestbook.write("cy_user", "visitor", "놀러왔어요~")
    entry_id = r.entry.entry_id
    assert guestbook.reply(entry_id, "visitor", "내 글에 내가?").status == "rejected"
    ok = guestbook.reply(entry_id, "cy_user", "반갑습니다!")
    assert ok.status == "replied"
    assert ok.entry.reply == "반갑습니다!"


def test_guestbook_empty_message_rejected(guestbook):
    assert guestbook.write("cy_user", "lazy", "   ").status == "rejected"
