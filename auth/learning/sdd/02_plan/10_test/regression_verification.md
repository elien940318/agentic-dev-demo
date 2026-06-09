# 회귀 검증 범위

## 직접 대상

| 모듈 | 검증 항목 |
|------|----------|
| `server/contexts/auth/otp.py` | 발급·검증·만료·잠금 전체 경로 |
| `server/contexts/auth/signup.py` | OTP 통과/실패, 멱등 재요청 |
| `server/contexts/auth/screens.py` | signup_otp HTML 스냅샷 정합성 |

## 회귀 대상 (공유 표면)

| 모듈 | 검증 이유 |
|------|----------|
| `server/contexts/auth/login.py` | 회원가입 추가로 로그인 흐름이 깨지지 않아야 함 |

## 제외 및 이유

- 외부 이메일 발송 서비스: 미구현(의존성 주입으로 단위 테스트에서 대체)
- DB 스키마: 인메모리 저장소 사용으로 마이그레이션 없음

## 자동화 게이트

```bash
python3 proof/run_proof.py                              # pytest AC-1~AC-5 + 회귀
python3 sdd/99_toolchain/01_automation/run_ui_parity.py  # UI parity 스냅샷
```
