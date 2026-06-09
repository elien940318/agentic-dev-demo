# 화면 빌드 요약: signup_otp UI 서버

## 구현 범위

| 모듈 | 역할 |
|------|------|
| `server/app.py` | Python 내장 `http.server` 기반 웹 서버, 포트 8000 |

## 동작

- `GET /` → `screens.render("signup_otp")` 출력을 전체 HTML 문서로 래핑해 반환
- CSS: 중앙 정렬 카드, OTP 입력 강조, 제출 버튼 스타일
- `screens.py` 미변경 → UI parity 게이트 영향 없음

## 실행

```bash
python3 server/app.py
# → http://localhost:8000/
```
