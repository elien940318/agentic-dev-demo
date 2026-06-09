# 화면 서빙 계획: signup_otp UI

## 범위

`server/app.py`에 Python 내장 `http.server`로 OTP 입력 화면을 브라우저에서 볼 수 있게 서빙한다.

## 가정

- 외부 패키지 추가 없이 Python 내장 모듈만 사용
- `screens.render("signup_otp")` 출력을 그대로 사용 (UI parity 게이트 변경 없음)
- 포트 8000, `http://localhost:8000` 접근

## 인수 기준

| ID | 기준 |
|----|------|
| SC-1 | `python3 server/app.py` 실행 시 포트 8000에서 서버 기동 |
| SC-2 | `GET http://localhost:8000/` → 완전한 HTML 문서 반환 (OTP 화면 포함) |
| SC-3 | 기존 UI parity 게이트 PASS 유지 |

## 실행 체크리스트

- [x] `sdd/01_planning/02_screen/signup_otp_screen.md` 화면 명세 작성
- [x] `sdd/02_plan/02_screen/signup_otp_ui.md` (이 파일) 작성
- [x] `server/app.py` 구현
- [x] 서버 기동 및 HTTP 응답 확인
- [x] 기존 UI parity 게이트 재확인 (PASS 유지)
- [x] `sdd/03_build/02_screen/signup_otp.md` 빌드 요약
- [x] `sdd/04_verify/02_screen/signup_otp.md` 검증 요약

## 검증

```bash
python3 server/app.py &
curl -s http://localhost:8000/ | grep "인증번호"
python3 sdd/99_toolchain/01_automation/run_ui_parity.py
```
