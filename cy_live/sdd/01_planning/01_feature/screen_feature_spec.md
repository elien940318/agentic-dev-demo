# 화면 parity · Acceptance Criteria (EARS)

> 01_planning: 요구사항을 검증 가능한 EARS로 정제. 이 명세가 가드레일.

**AC-1(메인)** The minihompy_main 화면은 shall 승인된 HTML 스냅샷과 일치하며,
다이어리·방명록·사진첩·일촌 네비게이션을 포함한다.

**AC-2(다이어리)** The diary_write 화면은 shall 승인된 HTML 스냅샷과 일치하며,
제목(maxlength=50)·내용·비공개 체크박스·저장 버튼을 포함한다.

**AC-3(방명록)** The guestbook 화면은 shall 승인된 HTML 스냅샷과 일치하며,
메시지(maxlength=200)·비밀글 체크박스·남기기 버튼을 포함한다.

## 검증 매핑

| AC | 테스트 |
| --- | --- |
| AC-1 | `tests/test_screen_parity.py::test_minihompy_main_parity` |
| AC-2 | `tests/test_screen_parity.py::test_diary_write_parity` |
| AC-3 | `tests/test_screen_parity.py::test_guestbook_parity` |

## 스냅샷 경로
- `sdd/04_verify/10_test/ui_parity/minihompy_main.html`
- `sdd/04_verify/10_test/ui_parity/diary_write.html`
- `sdd/04_verify/10_test/ui_parity/guestbook.html`
