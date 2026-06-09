# 99_toolchain: SDD 자동화 게이트

## 게이트 목록

| 스크립트 | 역할 | contract.json 키 |
|---------|------|-----------------|
| `run_ui_parity.py` | `signup_otp` HTML 스냅샷 정합성 검증 | `verify_dev` |
| `run_smoke.py` | HTTP 서버 end-to-end 기능 흐름 검증 | — |
| `run_all_gates.py` | build → proof → ui_parity → smoke 순차 실행 | — |

---

## run_ui_parity.py

`screens.render("signup_otp")` 출력을 캐노니컬 스냅샷
(`sdd/04_verify/10_test/ui_parity/signup_otp.html`)과 문자열 대조한다.

```bash
python3 sdd/99_toolchain/01_automation/run_ui_parity.py
# → RESULT: ui_parity 1/1  ·  PASS  (exit 0)
```

> 실 강의에서는 Playwright exactness gate가 이 자리에 온다.
> 브라우저 비가용 환경에서는 HTML 스냅샷 parity로 대체.

---

## run_smoke.py

`server/app.py` 를 서브프로세스(포트 18765)로 기동한 뒤 urllib 으로
전체 HTTP 흐름을 자동 검증한다.

| 케이스 | 검증 내용 |
|--------|----------|
| GET / | 회원가입 페이지 응답 |
| GET /login | 로그인 페이지 응답 |
| POST /otp/issue | 303 + Location otp= 코드 포함 |
| GET /signup | OTP 입력 화면, 발급 코드 표시 |
| POST /signup (올바른 OTP) | 가입 완료 |
| POST /signup (틀린 OTP) | 303 error=wrong_code |
| POST /signup (멱등 재가입) | replay 표시 |
| POST /login (등록 계정) | 로그인 성공 |
| POST /login (미등록 계정) | 로그인 실패 |

```bash
python3 sdd/99_toolchain/01_automation/run_smoke.py
# → [smoke] PASS · 9/9 passed  (exit 0)
```

---

## run_all_gates.py

build → proof → ui_parity → smoke 를 순서대로 실행한다.
하나라도 실패하면 즉시 중단.

```bash
python3 sdd/99_toolchain/01_automation/run_all_gates.py
# → 결과: PASS  (build, proof, ui_parity, smoke)
```
