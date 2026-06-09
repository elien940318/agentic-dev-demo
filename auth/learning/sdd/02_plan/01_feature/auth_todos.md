# auth 회원가입 OTP — 실행 계획

## 범위 (Scope)

`server/contexts/auth` 에 OTP 발급·검증·만료·잠금과 회원가입 멱등 처리를 구현한다.  
기존 로그인 흐름(`LoginService`)은 회귀 검증 대상으로만 포함한다.

## 가정 (Assumptions)

- 인메모리 저장소 사용 (DB 마이그레이션 불필요)
- OTP 발송 외부 서비스 미구현 (단위 테스트는 의존성 주입으로 결정적 처리)
- 단일 환경(로컬) 운용 — DEV/PROD 분리 없음

## 인수 기준 (Acceptance Criteria)

| ID | 기준 |
|----|------|
| AC-1 | 유효 OTP → 계정 생성, `created` 반환 |
| AC-2 | TTL 300s 초과 → `expired` 거부 |
| AC-3 | 오답 5회 누적 → `locked` 잠금 |
| AC-4 | 동일 이메일 재요청 → `replay=True`, 계정 중복 없음 |
| AC-5 | `signup_otp` HTML 스냅샷 정합성 |
| 회귀 | `LoginService` 동작 미손상 |

## 실행 체크리스트

- [x] `sdd/01_planning/01_feature/auth_feature_spec.md` EARS spec 작성
- [x] `sdd/02_plan/01_feature/auth_todos.md` (이 파일) 작성
- [x] `sdd/02_plan/10_test/regression_verification.md` 회귀 범위 정의
- [x] `server/shared/idem.py` — IdempotencyStore 구현
- [x] `server/contexts/auth/otp.py` — OTPService 구현
- [x] `server/contexts/auth/signup.py` — SignupService 구현
- [x] `server/contexts/auth/login.py` — LoginService 구현 (회귀 표면)
- [x] `server/contexts/auth/screens.py` — signup_otp 화면 렌더 구현
- [x] `conftest.py` — pytest 픽스처 (결정적 OTP + 제어 시계)
- [x] `tests/test_otp.py` — AC-1,2,3 단위 테스트
- [x] `tests/test_signup.py` — AC-1,4 단위 테스트
- [x] `tests/test_regression.py` — 회귀 테스트
- [x] `tests/test_screen_parity.py` — AC-5 UI parity 테스트
- [x] `python3 proof/run_proof.py` 통과
- [x] `python3 sdd/99_toolchain/01_automation/run_ui_parity.py` 통과
- [x] `sdd/03_build/01_feature/auth.md` 빌드 요약 기록
- [x] `sdd/04_verify/01_feature/auth.md` 검증 요약 기록
- [x] git commit & push

## 현재 노트 (Current Notes)

- 전 단계 구현 완료 · 모든 게이트 통과
- `OTPService`: clock·otp_gen 의존성 주입으로 결정론적 테스트 보장
- `SignupService`: `IdempotencyStore.issue_once`로 멱등 재요청 처리 (replay=True)
- 잔여 위험: 이메일 발송 연동 미구현, 인메모리 저장소(프로세스 재시작 시 초기화)

## 검증 결과 (Validation)

```bash
$ python3 -m compileall -q server
# 오류 없음

$ python3 proof/run_proof.py
10 passed in 0.02s
[proof] PASS · 10/10 passed

$ python3 sdd/99_toolchain/01_automation/run_ui_parity.py
UI parity (스냅샷 대조): 일치
RESULT: ui_parity 1/1  ·  PASS
```
