# 배포 상태: 회원가입 OTP 서비스

## 현재 상태

| 항목 | 내용 |
|------|------|
| 환경 | 로컬 (단일 환경, DEV/PROD 분리 없음) |
| 커밋 | `2bd3307` auth/learning: 회원가입 OTP 검증 구현 |
| 브랜치 | `main` |
| proof | PASS · 10/10 |
| UI parity | PASS · 1/1 |

## 구현 표면 (현재 라이브)

| 모듈 | 상태 |
|------|------|
| `server/contexts/auth/otp.py` | 운용 중 |
| `server/contexts/auth/signup.py` | 운용 중 |
| `server/contexts/auth/login.py` | 운용 중 (회귀 표면) |
| `server/contexts/auth/screens.py` | 운용 중 |
| `server/shared/idem.py` | 운용 중 |

## 모니터링 기준

```bash
python3 proof/run_proof.py                              # 10/10 PASS 유지
python3 sdd/99_toolchain/01_automation/run_ui_parity.py  # 1/1 PASS 유지
```

## 잔여 위험

- 인메모리 저장소: 영속성 없음 (실습 범위 한정)
- 이메일 발송 미연동: 외부 서비스 연동 시 별도 검증 필요
