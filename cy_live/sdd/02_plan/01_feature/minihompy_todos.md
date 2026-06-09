# 미니홈피 · todos + 실행 계획

- Owner: agentic-dev · Status: planned
- canonical: sdd/01_planning/01_feature/*_feature_spec.md

## Scope
싸이월드 미니홈피 핵심 도메인 3종 + 화면 parity
(다이어리 AC-1~5 / 방명록 AC-1~4 / 일촌 AC-1~5 / 화면 AC-1~3)

## Feature Items

| Code | 모듈 | 책임 | Status |
| --- | --- | --- | --- |
| CY-F001 | `server/contexts/minihompy/diary.py` | 다이어리 쓰기·비공개·댓글·멱등·삭제 | done |
| CY-F002 | `server/contexts/minihompy/guestbook.py` | 방명록 쓰기·읽기·비밀글·답글 | done |
| CY-F003 | `server/contexts/minihompy/ilchon.py` | 일촌 신청·수락·거절·목록 | done |
| CY-F004 | `server/contexts/minihompy/screens.py` | HTML 스냅샷 렌더 | done |
| CY-F005 | `server/shared/idem.py` | 멱등 공유 유틸 (auth 동일 패턴) | done |

## Acceptance Criteria Checklist

### 다이어리 (diary_feature_spec.md)
- [x] AC-1: write → post_id 반환
- [x] AC-2: private=True → 타인 get_posts에서 제외
- [x] AC-3: add_comment → comments 배열 추가
- [x] AC-4: 동일 요청 재시도 → replay=True, 글 수 1
- [x] AC-5: 주인 delete → 제거 / 타인 → rejected

### 방명록 (guestbook_feature_spec.md)
- [x] AC-1: write → status="written"
- [x] AC-2: read → 공개 항목 전체
- [x] AC-3: secret=True → 주인·작성자만 포함
- [x] AC-4: 주인 reply → entry.reply 저장 / 타인 → rejected

### 일촌 (ilchon_feature_spec.md)
- [x] AC-1: request → status="requested"
- [x] AC-2: accept → 양측 일촌 목록에 추가
- [x] AC-3: reject → 양측 일촌 목록 변경 없음
- [x] AC-4: list_ilchon → 수락된 일촌 전체
- [x] AC-5: 자기 자신·중복·이미 일촌 → rejected

### 화면 (screen_feature_spec.md)
- [x] AC-1: minihompy_main 스냅샷 일치
- [x] AC-2: diary_write 스냅샷 일치
- [x] AC-3: guestbook 스냅샷 일치

## 구현 순서
1. `server/shared/idem.py` (CY-F005) — 공유 유틸 먼저
2. `server/contexts/minihompy/diary.py` (CY-F001)
3. `server/contexts/minihompy/guestbook.py` (CY-F002)
4. `server/contexts/minihompy/ilchon.py` (CY-F003)
5. `server/contexts/minihompy/screens.py` (CY-F004) + 스냅샷 파일 확정
6. `tests/` + `conftest.py` — 테스트 작성
7. `proof/run_proof.py` — 게이트 구성
8. `contract.json` — 커맨드 등록
