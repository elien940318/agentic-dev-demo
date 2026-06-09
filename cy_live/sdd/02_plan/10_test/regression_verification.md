# 회귀 검증 범위

| 표면 | 분류 | 검증 |
| --- | --- | --- |
| 다이어리 쓰기·비공개·댓글·멱등·삭제 | direct | `test_diary.py` |
| 방명록 쓰기·읽기·비밀글·답글 | direct | `test_guestbook.py` |
| 일촌 신청·수락·거절·목록 | direct | `test_ilchon.py` |
| 화면 HTML 스냅샷 | direct | `test_screen_parity.py` |
| 도메인 간 격리 (다이어리 ↔ 방명록 ↔ 일촌) | shared | `test_regression.py` |

선정 근거:
- 다이어리와 방명록은 `server/shared/idem.py`를 공유하지 않으므로 독립적.
- 일촌 수락이 방명록 비밀글 열람 권한에 영향을 주지 않는지 격리 검증 필요.
- 각 도메인 서비스는 인메모리 상태를 독립적으로 보유: 교차 오염 불가.
