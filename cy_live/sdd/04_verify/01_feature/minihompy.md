# 미니홈피 · 검증 (retained): 회귀 4분면

> proof: `python3 proof/run_proof.py` → 26/26 PASS (exit 0).

| 분면 | 검증 대상 | 수용기준 | 결과 |
| --- | --- | --- | --- |
| 기능·다이어리 | 글 작성→비공개→댓글→멱등→삭제 | AC-1~5 | PASS |
| 기능·방명록 | 쓰기→읽기→비밀글→답글 | AC-1~4 | PASS |
| 기능·일촌 | 신청→수락→거절→목록·방어 | AC-1~5 | PASS |
| 화면 | 3개 스냅샷 parity | AC-1~3 | PASS |
| 회귀 | 도메인 간 격리 | shared | PASS |

## Residual Risk
- 실 브라우저(Playwright) 픽셀 비교·compose 부팅은 데모 범위 밖: HTML parity로 대체.
- 사진첩·도토리·스킨·BGM은 미구현(향후 확장).
