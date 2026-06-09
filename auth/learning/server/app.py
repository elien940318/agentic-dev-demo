# -*- coding: utf-8 -*-
"""OTP 회원가입 데모 웹 서버.
python3 server/app.py          → http://localhost:8000
python3 server/app.py <port>   → http://localhost:<port>
"""
import http.server
import os
import sys
import urllib.parse

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from server.contexts.auth import screens          # noqa: E402
from server.contexts.auth.login import LoginService   # noqa: E402
from server.contexts.auth.otp import OTPService       # noqa: E402
from server.contexts.auth.signup import SignupService  # noqa: E402

PORT = 8000

# 서버 수명과 동일한 인메모리 서비스 인스턴스
_otp = OTPService()
_signup = SignupService(_otp)

# ── 공통 스타일 ──────────────────────────────────────────────
_CSS = """
*, *::before, *::after { box-sizing: border-box; }
body {
  margin: 0; min-height: 100vh;
  display: flex; align-items: center; justify-content: center;
  background: #f0f2f5;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  color: #222;
}
.card {
  background: #fff; border-radius: 14px;
  box-shadow: 0 2px 20px rgba(0,0,0,.09);
  padding: 48px 40px; width: 380px;
  display: flex; flex-direction: column; gap: 16px;
}
h1 { margin: 0; font-size: 1.5rem; font-weight: 700; }
p  { margin: 0; font-size: 0.9rem; color: #555; line-height: 1.5; }
label { font-size: 0.85rem; font-weight: 600; color: #444; }
input[type=email], input[type=text] {
  width: 100%; padding: 11px 14px; font-size: 1rem;
  border: 1.5px solid #d0d5dd; border-radius: 8px; outline: none;
  transition: border-color .15s;
}
input[type=email]:focus, input[type=text]:focus { border-color: #4f6ef7; }
/* OTP 입력 — screens.render 의 input[name=otp] 스타일 */
main.signup input[name=otp] {
  width: 100%; padding: 12px 14px; font-size: 1.7rem;
  letter-spacing: 0.45em; text-align: center;
  border: 1.5px solid #d0d5dd; border-radius: 8px; outline: none;
  transition: border-color .15s;
}
main.signup input[name=otp]:focus { border-color: #4f6ef7; }
button, .btn {
  width: 100%; padding: 13px; font-size: 1rem; font-weight: 600;
  color: #fff; background: #4f6ef7; border: none; border-radius: 8px;
  cursor: pointer; transition: background .15s; text-align: center;
  text-decoration: none; display: block;
}
button:hover, .btn:hover { background: #3a57d4; }
.btn-ghost {
  background: none; color: #4f6ef7; border: 1.5px solid #4f6ef7;
  padding: 11px;
}
.btn-ghost:hover { background: #f0f4ff; }
.alert { padding: 10px 14px; border-radius: 8px; font-size: 0.88rem; line-height: 1.4; }
.error   { background: #fff0f0; color: #c0392b; border: 1px solid #f5c6c6; }
.success { background: #f0fff4; color: #1a7a3a; border: 1px solid #b7e4c7; }
.info    { background: #f0f4ff; color: #2c4abf; border: 1px solid #c3cff7; }
.row { display: flex; align-items: center; justify-content: center; gap: 6px; font-size: 0.85rem; }
.row a { color: #4f6ef7; text-decoration: none; }
.row a:hover { text-decoration: underline; }
.badge {
  display: inline-block; padding: 2px 8px; border-radius: 4px;
  font-size: 0.78rem; font-weight: 600;
  background: #fff3cd; color: #856404;
}
.mono { font-family: monospace; font-size: 0.8rem; color: #888; word-break: break-all; }
hr { border: none; border-top: 1px solid #eee; margin: 0; }
"""


def _wrap(title, body):
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <style>{_CSS}</style>
</head>
<body><div class="card">{body}</div></body>
</html>"""


# ── 에러 메시지 매핑 ─────────────────────────────────────────
_REASON = {
    "wrong_code": "인증번호가 틀렸습니다.",
    "expired":    "인증번호가 만료됐습니다 (유효시간 5분). 다시 발급해주세요.",
    "locked":     "오답 5회 초과로 잠겼습니다. 다시 발급해주세요.",
    "no_otp":     "인증번호가 발급되지 않았습니다.",
}


def _err(reason):
    return _REASON.get(reason, reason)


# ── 각 페이지 ────────────────────────────────────────────────

def page_email(error=""):
    err = f'<div class="alert error">{error}</div>' if error else ""
    return _wrap("회원가입", f"""
      <h1>회원가입</h1>
      <p>가입할 이메일을 입력하면 인증번호를 발급합니다.</p>
      {err}
      <form method="post" action="/otp/issue">
        <label for="em">이메일</label><br>
        <input id="em" type="email" name="email" placeholder="a@x.com" required autofocus>
        <br><br>
        <button type="submit">인증번호 받기</button>
      </form>
      <hr>
      <div class="row">
        <span>이미 계정이 있으신가요?</span>
        <a href="/login">로그인</a>
      </div>
    """)


def page_otp(email, code, error=""):
    """screens.render("signup_otp") 의 <main> 컴포넌트를 폼으로 래핑."""
    err = f'<div class="alert error">{_err(error)}</div>' if error else ""
    demo = f'<div class="alert info">📬 발급된 인증번호 (데모): <strong>{code}</strong></div>'
    otp_component = screens.render("signup_otp")   # UI parity 대상 컴포넌트 그대로 사용
    return _wrap("인증번호 입력", f"""
      {demo}
      {err}
      <form method="post" action="/signup">
        <input type="hidden" name="email" value="{email}">
        <input type="hidden" name="otp_issued" value="{code}">
        {otp_component}
      </form>
      <div class="row"><a href="/">이메일 다시 입력</a></div>
    """)


def page_signup_result(result, issued_code):
    if result.status == "created":
        replay = ' <span class="badge">재가입 (멱등)</span>' if result.replay else ""
        key_short = result.idempotency_key[:20] + "…"
        body = f"""
          <h1>가입 완료 ✓</h1>
          <div class="alert success">
            <strong>{result.email}</strong> 계정이 생성됐습니다.{replay}
          </div>
          <p class="mono">idempotency_key: {key_short}</p>
          <a class="btn" href="/login">로그인하기</a>
          <a class="btn btn-ghost" href="/">다시 가입해보기</a>
        """
    else:
        body = f"""
          <h1>가입 실패</h1>
          <div class="alert error">{_err(result.reason)}</div>
          <a class="btn" href="/">처음으로</a>
        """
    return _wrap("회원가입 결과", body)


def page_login(error=""):
    err = f'<div class="alert error">{error}</div>' if error else ""
    return _wrap("로그인", f"""
      <h1>로그인</h1>
      {err}
      <form method="post" action="/login">
        <label for="em">이메일</label><br>
        <input id="em" type="email" name="email" placeholder="a@x.com" required autofocus>
        <br><br>
        <button type="submit">로그인</button>
      </form>
      <hr>
      <div class="row">
        <span>계정이 없으신가요?</span>
        <a href="/">회원가입</a>
      </div>
    """)


def page_login_result(email, ok):
    if ok:
        body = f"""
          <h1>로그인 성공 ✓</h1>
          <div class="alert success"><strong>{email}</strong> 님, 환영합니다!</div>
          <a class="btn btn-ghost" href="/">처음으로</a>
        """
    else:
        body = f"""
          <h1>로그인 실패</h1>
          <div class="alert error">등록되지 않은 계정입니다: <strong>{email}</strong></div>
          <a class="btn" href="/login">다시 시도</a>
          <a class="btn btn-ghost" href="/">회원가입</a>
        """
    return _wrap("로그인 결과", body)


# ── HTTP 핸들러 ──────────────────────────────────────────────

class AppHandler(http.server.BaseHTTPRequestHandler):

    def _qs(self):
        if "?" not in self.path:
            return {}
        return urllib.parse.parse_qs(self.path.split("?", 1)[1])

    def _form(self):
        n = int(self.headers.get("Content-Length", 0))
        return urllib.parse.parse_qs(self.rfile.read(n).decode("utf-8"))

    def _send(self, html, status=200):
        data = html.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _redirect(self, loc):
        self.send_response(303)
        self.send_header("Location", loc)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def _get(self, k, src, default=""):
        return (src.get(k) or [default])[0]

    # ── GET 라우팅 ────────────────────────────────────────────

    def do_GET(self):
        path = self.path.split("?")[0]
        qs   = self._qs()

        if path == "/":
            self._send(page_email())

        elif path == "/signup":
            email = self._get("email", qs)
            code  = self._get("otp",   qs)
            error = self._get("error", qs)
            self._send(page_otp(email, code, error))

        elif path == "/login":
            self._send(page_login())

        else:
            self._send("<h1>404</h1>", 404)

    # ── POST 라우팅 ───────────────────────────────────────────

    def do_POST(self):
        f = self._form()

        # 1) OTP 발급
        if self.path == "/otp/issue":
            email = self._get("email", f).strip()
            if not email:
                self._send(page_email(error="이메일을 입력해주세요."))
                return
            code = _otp.issue(email)
            loc  = f"/signup?email={urllib.parse.quote(email)}&otp={code}"
            self._redirect(loc)

        # 2) 회원가입 (OTP 검증 + 계정 생성)
        elif self.path == "/signup":
            email = self._get("email",      f).strip()
            code  = self._get("otp",        f).strip()
            issued = self._get("otp_issued", f).strip()
            result = _signup.signup(email, code)
            if result.status == "rejected":
                # 재시도: 같은 화면으로, 에러만 표시
                loc = (f"/signup?email={urllib.parse.quote(email)}"
                       f"&otp={urllib.parse.quote(issued)}"
                       f"&error={result.reason}")
                self._redirect(loc)
            else:
                self._send(page_signup_result(result, issued))

        # 3) 로그인
        elif self.path == "/login":
            email = self._get("email", f).strip()
            if not email:
                self._send(page_login(error="이메일을 입력해주세요."))
                return
            login = LoginService(_signup.accounts)
            ok    = login.login(email)["status"] == "ok"
            self._send(page_login_result(email, ok))

        else:
            self._send("<h1>404</h1>", 404)

    def log_message(self, fmt, *args):
        print(f"[{self.address_string()}] {fmt % args}")


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else PORT
    with http.server.HTTPServer(("", port), AppHandler) as httpd:
        print(f"서버 기동: http://localhost:{port}/  (종료: Ctrl+C)")
        httpd.serve_forever()
