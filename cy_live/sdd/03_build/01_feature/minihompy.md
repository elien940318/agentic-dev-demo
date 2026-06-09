# 미니홈피 · current-state

> 03_build: Overwrite Rule(지금 상태 1벌).

## Absorbed Planning
- `01_planning/01_feature/diary_feature_spec.md` (AC-1~5)
- `01_planning/01_feature/guestbook_feature_spec.md` (AC-1~4)
- `01_planning/01_feature/ilchon_feature_spec.md` (AC-1~5)
- `01_planning/01_feature/screen_feature_spec.md` (AC-1~3)
- `02_plan/01_feature/minihompy_todos.md` (CY-F001~F005)

## Runtime Assembly
- `DiaryService.write(owner, title, content)` → `IdempotencyStore.issue_once` → 글 생성
- `GuestbookService.write/read/reply` → 방명록 CRUD
- `IlchonService.request/accept/reject` → 양방향 일촌 관계
- 화면: `screens.render("minihompy_main"|"diary_write"|"guestbook")`

## Modules

| 코드 | 모듈 | 책임 | AC |
| --- | --- | --- | --- |
| CY-F001 | `contexts/minihompy/diary.py` | 다이어리 쓰기·비공개·댓글·멱등·삭제 | 다1~5 |
| CY-F002 | `contexts/minihompy/guestbook.py` | 방명록 쓰기·읽기·비밀글·답글 | 방1~4 |
| CY-F003 | `contexts/minihompy/ilchon.py` | 일촌 신청·수락·거절·목록·방어 | 일1~5 |
| CY-F004 | `contexts/minihompy/screens.py` | HTML 스냅샷 렌더 | 화1~3 |
| CY-F005 | `shared/idem.py` | idempotency_key + IdempotencyStore | 다4 |
