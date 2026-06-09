# 회원가입 OTP 기능 명세 (EARS)

> 출처: `sdd/00_sources/02_requirements/auth-signup.md`

## AC-1 · OTP 검증 통과 시 계정 생성

**WHEN** 사용자가 유효한 6자리 OTP를 제출하면  
**THE SYSTEM SHALL** 계정을 생성하고 `created` 상태를 반환한다.

## AC-2 · OTP 유효기간

**WHILE** OTP 발급 후 300초가 경과한 상태이면  
**THE SYSTEM SHALL** 해당 OTP를 거부하고 `expired` 이유를 반환한다.

## AC-3 · 무차별 대입 잠금

**WHEN** 동일 OTP에 대해 오답이 5회 누적되면  
**THE SYSTEM SHALL** 해당 OTP를 잠금 상태로 전환하고 이후 모든 시도를 `locked` 이유로 거부한다.

## AC-4 · 멱등 가입 (중복 계정 방지)

**WHEN** 이미 성공적으로 처리된 가입 요청과 동일한 이메일로 재요청이 오면  
**THE SYSTEM SHALL** 새 계정을 생성하지 않고 기존 결과를 재반환(`replay=True`)한다.

## AC-5 · UI 정합성

**THE SYSTEM SHALL** `signup_otp` 화면을 `sdd/04_verify/10_test/ui_parity/signup_otp.html` 스냅샷과 정확히 일치하는 HTML로 렌더한다.

## 회귀 · 기존 로그인 흐름 미손상

**WHEN** 회원가입 기능이 추가된 이후에도  
**THE SYSTEM SHALL** `LoginService`가 등록된 계정에 `ok`, 미등록 계정에 `denied`를 반환한다.
