# -*- coding: utf-8 -*-
"""일촌: AC-1~5 검증."""


def test_ilchon_request(ilchon):
    """AC-1: 일촌 신청 → status=requested."""
    assert ilchon.request("user_a", "user_b", "일촌 맺어요!").status == "requested"


def test_ilchon_accept(ilchon):
    """AC-2: 수락 → 양방향 관계 성립."""
    ilchon.request("user_a", "user_b")
    assert ilchon.accept("user_a", "user_b").status == "accepted"
    assert "user_b" in ilchon.list_ilchon("user_a")
    assert "user_a" in ilchon.list_ilchon("user_b")


def test_ilchon_reject(ilchon):
    """AC-3: 거절 → 양측 일촌 목록 변경 없음."""
    ilchon.request("user_a", "user_b")
    assert ilchon.reject("user_a", "user_b").status == "rejected"
    assert "user_b" not in ilchon.list_ilchon("user_a")


def test_ilchon_list(ilchon):
    """AC-4: 일촌 목록 조회."""
    ilchon.request("user_a", "user_b")
    ilchon.accept("user_a", "user_b")
    ilchon.request("user_a", "user_c")
    ilchon.accept("user_a", "user_c")
    assert sorted(ilchon.list_ilchon("user_a")) == ["user_b", "user_c"]


def test_ilchon_self_request_rejected(ilchon):
    """AC-5: 자기 자신에게 신청 거절."""
    assert ilchon.request("user_a", "user_a").status == "rejected"


def test_ilchon_duplicate_request_rejected(ilchon):
    """AC-5: pending 중 중복 신청 거절."""
    ilchon.request("user_a", "user_b")
    r = ilchon.request("user_a", "user_b")
    assert r.status == "rejected"
    assert "이미 일촌 신청 중" in r.reason


def test_ilchon_already_friends_rejected(ilchon):
    """AC-5: 이미 일촌 재신청 거절."""
    ilchon.request("user_a", "user_b")
    ilchon.accept("user_a", "user_b")
    assert ilchon.request("user_a", "user_b").status == "rejected"
