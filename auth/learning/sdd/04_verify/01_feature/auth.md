# 회원가입 OTP — 검증 요약

## 게이트 실행 결과

### 1. 컴파일 (build gate)

```
$ python3 -m compileall -q server
# 오류 없음 — BUILD OK
```

### 2. proof (pytest · 기능·회귀)

```
$ python3 proof/run_proof.py
..........  [100%]
10 passed in 0.02s
[proof] PASS · 10/10 passed → tmp/proof-results.json
```

| 테스트 | AC | 결과 |
|--------|----|------|
| test_otp_issue_and_verify | AC-1 | PASS |
| test_otp_no_issue | AC-1 | PASS |
| test_otp_wrong_then_lock | AC-3 | PASS |
| test_otp_expiry | AC-2 | PASS |
| test_signup_after_otp | AC-1 | PASS |
| test_signup_rejected_wrong_otp | AC-1 | PASS |
| test_signup_idempotent | AC-4 | PASS |
| test_signup_screen_parity | AC-5 | PASS |
| test_signup_screen_essentials | AC-5 | PASS |
| test_regression_login_existing_account | 회귀 | PASS |

### 3. UI parity (화면 스냅샷 정합성)

```
$ python3 sdd/99_toolchain/01_automation/run_ui_parity.py
화면: signup_otp
스냅샷: sdd/04_verify/10_test/ui_parity/signup_otp.html
UI parity (스냅샷 대조): 일치
RESULT: ui_parity 1/1  ·  PASS
```

## 회귀 검증 결과 (4분면)

| 분면 | 대상 | 결과 |
|------|------|------|
| 직접 — 기능 | `OTPService` (AC-1,2,3), `SignupService` (AC-1,4) | PASS (7/7) |
| 직접 — 화면 | `screens.render("signup_otp")` (AC-5) | PASS (2/2) |
| 회귀 — 공유 표면 | `LoginService` (기존 로그인 흐름) | PASS (1/1) |
| 회귀 — 외부 의존 | 이메일 발송 서비스 (미구현) | 해당 없음 |

## 잔여 위험 (Residual Risk)

- 이메일 발송 연동 미검증: `OTPService.issue`는 코드만 반환, 실제 발송 서비스 없음
- 영속 저장소 없음: 프로세스 재시작 시 OTP·계정 초기화

## 회귀 범위 참조

`sdd/02_plan/10_test/regression_verification.md`
