# 방명록 · Acceptance Criteria (EARS)

> 01_planning: 요구사항을 검증 가능한 EARS로 정제. 이 명세가 가드레일.

**AC-1** When 방문자가 메시지(200자 이내)를 입력하면, the system shall
방명록 항목을 생성하고 status="written"을 반환한다.

**AC-2** When 방문자가 방명록을 열람하면, the system shall
공개 항목 전체를 반환한다.

**AC-3** While 항목이 비밀글(secret=True)일 때, when 홈피 주인 또는 작성자가
아닌 사용자가 열람하면, the system shall 해당 항목을 결과에서 제외한다.

**AC-4** When 홈피 주인이 항목에 답글을 달면, the system shall
entry.reply에 텍스트를 저장한다.
When 홈피 주인이 아닌 사용자가 답글을 시도하면, the system shall rejected를 반환한다.

## 검증 매핑

| AC | 테스트 |
| --- | --- |
| AC-1 | `tests/test_guestbook.py::test_guestbook_write` |
| AC-2 | `tests/test_guestbook.py::test_guestbook_read` |
| AC-3 | `tests/test_guestbook.py::test_guestbook_secret_visibility` |
| AC-4 | `tests/test_guestbook.py::test_guestbook_reply` |
| 회귀 | `tests/test_regression.py` |
