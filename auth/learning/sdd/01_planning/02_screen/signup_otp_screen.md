# 화면 명세: signup_otp (OTP 입력 화면)

## 스냅샷 기준

`sdd/04_verify/10_test/ui_parity/signup_otp.html`

## 구성 요소

| 요소 | 태그 | 속성 |
|------|------|------|
| 컨테이너 | `<main class="signup">` | — |
| 제목 | `<h1>` | 인증번호 입력 |
| 안내문 | `<p>` | 이메일로 받은 6자리 인증번호를 입력하세요. |
| 입력 | `<input>` | name="otp", inputmode="numeric", maxlength="6" |
| 제출 버튼 | `<button type="submit">` | 확인 |

## 브라우저 서빙 요구사항

- `GET /` → OTP 입력 화면 반환
- `screens.render("signup_otp")` 출력을 전체 HTML 문서로 래핑
- 기본 CSS 적용 (가독성 확보)
- 기존 UI parity 게이트(`run_ui_parity.py`) 변경 없음
