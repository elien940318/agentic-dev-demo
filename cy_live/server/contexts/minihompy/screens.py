# -*- coding: utf-8 -*-
"""화면 렌더: 싸이월드 미니홈피 주요 화면 HTML 스냅샷 (AC-1~3).

UI parity(스냅샷 일치)의 대상. Playwright exactness 미가용 환경에서는
결정적 HTML 스냅샷 비교로 대체한다.
"""

MINIHOMPY_MAIN_HTML = (
    '<main class="minihompy">'
    '<header class="minihompy-header">'
    '<div class="minime"></div>'
    '<h1 class="hompy-title">미니홈피</h1>'
    '<nav>'
    '<a href="#diary">다이어리</a>'
    '<a href="#guestbook">방명록</a>'
    '<a href="#photo">사진첩</a>'
    '<a href="#ilchon">일촌</a>'
    '</nav>'
    '</header>'
    '<section class="today-visitor">'
    '<span class="label">오늘의 방문자</span>'
    '<span class="count">0</span>'
    '</section>'
    '</main>'
)

DIARY_WRITE_HTML = (
    '<main class="diary-write">'
    '<h1>다이어리</h1>'
    '<form class="diary-form">'
    '<input name="title" placeholder="제목을 입력하세요" maxlength="50"/>'
    '<textarea name="content" placeholder="오늘의 이야기를 적어보세요" maxlength="2000"></textarea>'
    '<label><input type="checkbox" name="private"/>비공개</label>'
    '<button type="submit">저장</button>'
    '</form>'
    '</main>'
)

GUESTBOOK_HTML = (
    '<main class="guestbook">'
    '<h1>방명록</h1>'
    '<form class="guestbook-form">'
    '<textarea name="message" placeholder="방명록을 남겨보세요" maxlength="200"></textarea>'
    '<label><input type="checkbox" name="secret"/>비밀글</label>'
    '<button type="submit">남기기</button>'
    '</form>'
    '<section class="guestbook-list"></section>'
    '</main>'
)

SCREENS = {
    "minihompy_main": MINIHOMPY_MAIN_HTML,
    "diary_write": DIARY_WRITE_HTML,
    "guestbook": GUESTBOOK_HTML,
}


def render(screen):
    return SCREENS[screen]
