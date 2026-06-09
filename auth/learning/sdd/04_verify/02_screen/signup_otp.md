# 화면 검증 요약: signup_otp UI 서버

## 게이트 실행 결과

### SC-1·SC-2 HTTP 응답 확인

```
$ python3 server/app.py &
$ curl -s http://localhost:8000/
인증번호 입력: True
maxlength="6": True
응답 길이: 1766 bytes
```

### SC-3 UI parity 게이트 (기존 유지)

```
$ python3 sdd/99_toolchain/01_automation/run_ui_parity.py
화면: signup_otp
스냅샷: sdd/04_verify/10_test/ui_parity/signup_otp.html
UI parity (스냅샷 대조): 일치
RESULT: ui_parity 1/1  ·  PASS
```

## 잔여 위험

- HTTPS 미적용 (로컬 실습 범위)
- OTP 제출 처리 미구현 (GET 서빙만 존재, 폼 액션 없음)
