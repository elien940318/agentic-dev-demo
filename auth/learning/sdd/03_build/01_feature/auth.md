# 회원가입 OTP — 빌드 요약

## 구현 범위

| 모듈 | 역할 |
|------|------|
| `server/shared/idem.py` | `IdempotencyStore` + `idempotency_key` — SHA-256 기반 중복 차단 |
| `server/contexts/auth/otp.py` | `OTPService` — 발급·검증·TTL 만료·5회 잠금 (clock·otp_gen 주입) |
| `server/contexts/auth/signup.py` | `SignupService` — OTP 검증 통과 시 계정 생성, 멱등 재요청 처리 |
| `server/contexts/auth/login.py` | `LoginService` — 기존 로그인 흐름 (회귀 표면) |
| `server/contexts/auth/screens.py` | `render("signup_otp")` — OTP 입력 화면 HTML |
| `conftest.py` | pytest 픽스처 — 고정 OTP(`123456`) + 제어 시계 |
| `tests/test_otp.py` | AC-1,2,3 단위 테스트 4개 |
| `tests/test_signup.py` | AC-1,4 단위 테스트 3개 |
| `tests/test_regression.py` | 회귀 테스트 1개 |
| `tests/test_screen_parity.py` | AC-5 UI parity 테스트 2개 |

## 주요 설계 결정

- OTP 저장소: 인메모리 dict — `(email, purpose)` 키
- 결정론적 테스트: `clock`·`otp_gen` 의존성 주입으로 시간·난수 제거
- 멱등 처리: `IdempotencyStore.issue_once` — 동일 키 재호출 시 캐시 반환, `replay=True` 표시
- 회귀 표면: `LoginService`는 `SignupService.accounts`를 공유해 연동 검증

## 사용자 가시 동작

- 유효 OTP → `SignupResult(status="created")`
- 오답 OTP → `SignupResult(status="rejected", reason="wrong_code")`
- TTL 초과 → `SignupResult(status="rejected", reason="expired")`
- 5회 오답 → `SignupResult(status="rejected", reason="locked")`
- 동일 이메일 재요청 → `SignupResult(status="created", replay=True)`, 계정 1개 유지
- `signup_otp` 화면 → 스냅샷과 정확히 일치하는 HTML 렌더
