# -*- coding: utf-8 -*-
"""OTP 화면 웹 서버. python3 server/app.py 로 실행, http://localhost:8000 접속."""
import http.server
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from server.contexts.auth import screens  # noqa: E402

PORT = 8000

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>회원가입 — 인증번호 입력</title>
  <style>
    *, *::before, *::after {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      background: #f5f5f5;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      color: #222;
    }}
    main.signup {{
      background: #fff;
      border-radius: 12px;
      box-shadow: 0 2px 16px rgba(0,0,0,.08);
      padding: 48px 40px;
      width: 360px;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }}
    main.signup h1 {{
      margin: 0;
      font-size: 1.5rem;
      font-weight: 700;
    }}
    main.signup p {{
      margin: 0;
      font-size: 0.9rem;
      color: #555;
    }}
    main.signup input {{
      width: 100%;
      padding: 12px 14px;
      font-size: 1.5rem;
      letter-spacing: 0.4em;
      text-align: center;
      border: 1.5px solid #ccc;
      border-radius: 8px;
      outline: none;
      transition: border-color .15s;
    }}
    main.signup input:focus {{ border-color: #4f6ef7; }}
    main.signup button {{
      width: 100%;
      padding: 13px;
      font-size: 1rem;
      font-weight: 600;
      color: #fff;
      background: #4f6ef7;
      border: none;
      border-radius: 8px;
      cursor: pointer;
      transition: background .15s;
    }}
    main.signup button:hover {{ background: #3a57d4; }}
  </style>
</head>
<body>
  {body}
</body>
</html>
"""


class OTPHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        body = screens.render("signup_otp")
        page = HTML_TEMPLATE.format(body=body).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(page)))
        self.end_headers()
        self.wfile.write(page)

    def log_message(self, fmt, *args):
        print(f"[{self.address_string()}] {fmt % args}")


if __name__ == "__main__":
    with http.server.HTTPServer(("", PORT), OTPHandler) as httpd:
        print(f"서버 기동: http://localhost:{PORT}/  (종료: Ctrl+C)")
        httpd.serve_forever()
