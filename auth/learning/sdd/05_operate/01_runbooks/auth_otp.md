# 런북: 회원가입 OTP 서비스

## 검증 실행

```bash
# 빌드 확인
python3 -m compileall -q server

# 기능·회귀 테스트
python3 proof/run_proof.py

# UI 정합성
python3 sdd/99_toolchain/01_automation/run_ui_parity.py
```

## 장애 대응

| 증상 | 원인 | 조치 |
|------|------|------|
| `verify` → `locked` | 5회 오답 누적 | 프로세스 재시작 (인메모리 초기화) 또는 `_store` 직접 삭제 |
| `verify` → `expired` | TTL 300s 초과 | `OTPService.issue`를 재호출해 새 코드 발급 |
| `verify` → `no_otp` | 발급 없이 검증 시도 | `OTPService.issue` 선행 호출 확인 |
| UI parity FAIL | `screens.py` HTML 변경 | 스냅샷(`sdd/04_verify/10_test/ui_parity/signup_otp.html`)과 렌더 결과 대조 후 수정 |

## 잔여 위험

- 인메모리 저장소: 프로세스 재시작 시 OTP·계정 데이터 초기화
- 이메일 발송 미연동: `OTPService.issue` 코드만 반환, 실제 전송 없음
