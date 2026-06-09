# -*- coding: utf-8 -*-
"""화면 parity: AC-1~3 검증 (Playwright exactness 대용)."""
import pathlib

from server.contexts.minihompy import screens

SNAP_DIR = (pathlib.Path(__file__).resolve().parents[1]
            / "sdd/04_verify/10_test/ui_parity")


def test_minihompy_main_parity():
    """AC-1: 메인 화면 스냅샷 일치."""
    want = (SNAP_DIR / "minihompy_main.html").read_text(encoding="utf-8").strip()
    assert screens.render("minihompy_main").strip() == want


def test_diary_write_parity():
    """AC-2: 다이어리 작성 화면 스냅샷 일치."""
    want = (SNAP_DIR / "diary_write.html").read_text(encoding="utf-8").strip()
    assert screens.render("diary_write").strip() == want


def test_guestbook_parity():
    """AC-3: 방명록 화면 스냅샷 일치."""
    want = (SNAP_DIR / "guestbook.html").read_text(encoding="utf-8").strip()
    assert screens.render("guestbook").strip() == want


def test_screen_essentials_minihompy():
    html = screens.render("minihompy_main")
    assert "다이어리" in html and "방명록" in html and "일촌" in html


def test_screen_essentials_diary():
    html = screens.render("diary_write")
    assert "비공개" in html and 'maxlength="50"' in html


def test_screen_essentials_guestbook():
    html = screens.render("guestbook")
    assert "비밀글" in html and 'maxlength="200"' in html
