# -*- coding: utf-8 -*-
"""회귀: 도메인 간 격리 (다이어리 ↔ 방명록 ↔ 일촌)."""
from server.contexts.minihompy.diary import DiaryService
from server.contexts.minihompy.guestbook import GuestbookService
from server.contexts.minihompy.ilchon import IlchonService


def test_regression_diary_unaffected_by_guestbook():
    """방명록 쓰기가 다이어리 상태를 오염시키지 않는다."""
    diary = DiaryService()
    gb = GuestbookService()
    gb.write("cy_user", "friend", "놀러왔어요")
    r = diary.write("cy_user", "일기", "방명록 쓴 날")
    assert r.status == "created"
    assert len(diary.get_posts("cy_user", viewer="cy_user")) == 1


def test_regression_ilchon_does_not_affect_secret_guestbook():
    """일촌 관계가 방명록 비밀글 열람 권한에 영향을 주지 않는다."""
    gb = GuestbookService()
    ilchon = IlchonService()
    gb.write("cy_user", "stranger", "비밀입니다", secret=True)
    ilchon.request("stranger", "cy_user")
    ilchon.accept("stranger", "cy_user")
    # stranger 본인이 쓴 비밀글이므로 열람 가능
    assert len(gb.read("cy_user", viewer="stranger")) == 1
    # 일촌이지만 작성자도 주인도 아닌 third_party는 열람 불가
    assert len(gb.read("cy_user", viewer="third_party")) == 0
