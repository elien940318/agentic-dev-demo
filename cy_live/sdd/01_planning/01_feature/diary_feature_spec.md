# 다이어리 · Acceptance Criteria (EARS)

> 01_planning: 요구사항을 검증 가능한 EARS로 정제. 이 명세가 가드레일.

**AC-1** When 사용자가 제목·내용을 입력하면, the system shall 다이어리 글을 생성하고
고유 post_id를 반환한다.

**AC-2** While 글이 비공개(private=True)일 때, when 홈피 주인이 아닌 사용자가
조회하면, the system shall 해당 글을 결과에서 제외한다.

**AC-3** When 방문자가 존재하는 글에 댓글을 작성하면, the system shall
댓글 목록에 commenter·text·시각을 추가한다.

**AC-4** When 동일한 (owner, title, content) 요청이 재시도되면, the system shall
멱등성을 보장해 글을 중복 생성하지 않는다 (replay=True 반환).

**AC-5** When 홈피 주인이 글 삭제를 요청하면, the system shall 글을 제거한다.
When 타인이 삭제를 요청하면, the system shall rejected를 반환한다.

## 검증 매핑

| AC | 테스트 |
| --- | --- |
| AC-1 | `tests/test_diary.py::test_diary_write_success` |
| AC-2 | `tests/test_diary.py::test_diary_private_hidden_from_others` |
| AC-3 | `tests/test_diary.py::test_diary_comment` |
| AC-4 | `tests/test_diary.py::test_diary_idempotent` |
| AC-5 | `tests/test_diary.py::test_diary_delete` |
| 회귀 | `tests/test_regression.py` |
