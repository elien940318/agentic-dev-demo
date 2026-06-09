# 화면 3종 · 검증 (retained)

| 화면 | 스냅샷 | 결과 |
| --- | --- | --- |
| minihompy_main | `ui_parity/minihompy_main.html` | PASS |
| diary_write | `ui_parity/diary_write.html` | PASS |
| guestbook | `ui_parity/guestbook.html` | PASS |

## 필수 요소 검증
- 메인: 다이어리·방명록·사진첩·일촌 네비, 오늘의 방문자
- 다이어리: 제목(maxlength=50), 내용, 비공개 체크박스, 저장 버튼
- 방명록: 메시지(maxlength=200), 비밀글 체크박스, 남기기 버튼

## Residual Risk
- 실제 렌더 픽셀/반응형 레이아웃은 미검증(브라우저 비가용).
