# -*- coding: utf-8 -*-
"""HTTP 서버 스모크 테스트: 실제 요청·응답으로 전체 기능 흐름을 검증한다.

server/app.py 를 서브프로세스로 띄우고, urllib 으로 HTTP 요청을 보내
회원가입·OTP·멱등·에러·로그인 흐름을 end-to-end 로 확인한다.
exit 0 = 전 케이스 통과.

사용:
    python3 sdd/99_toolchain/01_automation/run_smoke.py
"""
import http.client
import json
import pathlib
import subprocess
import sys
import time
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parents[3]
PORT = 18765   # 기본 8000 과 충돌하지 않는 전용 포트


# ── HTTP 헬퍼 ────────────────────────────────────────────────

def _request(method, path, body=None):
    conn = http.client.HTTPConnection("127.0.0.1", PORT, timeout=5)
    headers = {}
    data = None
    if body:
        data = urllib.parse.urlencode(body).encode()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    conn.request(method, path, body=data, headers=headers)
    resp = conn.getresponse()
    location = resp.getheader("Location", "")
    html = resp.read().decode("utf-8", errors="replace")
    conn.close()
    return resp.status, location, html


def _issue_otp(email):
    """OTP 발급 후 리다이렉트 URL 에서 코드를 추출한다."""
    status, loc, _ = _request("POST", "/otp/issue", {"email": email})
    assert status == 303, f"OTP 발급 리다이렉트 실패: {status}"
    qs = urllib.parse.parse_qs(urllib.parse.urlparse(loc).query)
    code = qs["otp"][0]
    return code


# ── 테스트 케이스 ────────────────────────────────────────────

CASES = []


def case(name):
    def deco(fn):
        CASES.append((name, fn))
        return fn
    return deco


@case("GET / → 회원가입 페이지")
def _():
    status, _, html = _request("GET", "/")
    assert status == 200
    assert "회원가입" in html


@case("GET /login → 로그인 페이지")
def _():
    status, _, html = _request("GET", "/login")
    assert status == 200
    assert "로그인" in html


@case("POST /otp/issue → 303 + otp 코드 포함 Location")
def _():
    status, loc, _ = _request("POST", "/otp/issue", {"email": "smoke1@x.com"})
    assert status == 303
    assert "otp=" in loc


@case("GET /signup → OTP 입력 페이지 (발급 코드 표시)")
def _():
    code = _issue_otp("smoke2@x.com")
    status, _, html = _request("GET", f"/signup?email=smoke2%40x.com&otp={code}")
    assert status == 200
    assert "인증번호 입력" in html
    assert code in html


@case("POST /signup (올바른 OTP) → 가입 완료")
def _():
    code = _issue_otp("smoke3@x.com")
    status, _, html = _request("POST", "/signup",
                                {"email": "smoke3@x.com", "otp": code, "otp_issued": code})
    assert status == 200
    assert "가입 완료" in html


@case("POST /signup (틀린 OTP) → 303 error=wrong_code")
def _():
    _issue_otp("smoke4@x.com")
    status, loc, _ = _request("POST", "/signup",
                               {"email": "smoke4@x.com", "otp": "000000", "otp_issued": "000000"})
    assert status == 303
    assert "wrong_code" in loc


@case("POST /signup (멱등 재가입) → replay 표시")
def _():
    code = _issue_otp("smoke5@x.com")
    _request("POST", "/signup", {"email": "smoke5@x.com", "otp": code, "otp_issued": code})
    code2 = _issue_otp("smoke5@x.com")
    status, _, html = _request("POST", "/signup",
                                {"email": "smoke5@x.com", "otp": code2, "otp_issued": code2})
    assert status == 200
    assert "재가입" in html


@case("POST /login (등록 계정) → 로그인 성공")
def _():
    code = _issue_otp("smoke6@x.com")
    _request("POST", "/signup", {"email": "smoke6@x.com", "otp": code, "otp_issued": code})
    status, _, html = _request("POST", "/login", {"email": "smoke6@x.com"})
    assert status == 200
    assert "로그인 성공" in html


@case("POST /login (미등록 계정) → 로그인 실패")
def _():
    status, _, html = _request("POST", "/login", {"email": "nobody_smoke@x.com"})
    assert status == 200
    assert "로그인 실패" in html


# ── 메인 ────────────────────────────────────────────────────

def _wait_ready(timeout=5):
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            conn = http.client.HTTPConnection("127.0.0.1", PORT, timeout=1)
            conn.request("GET", "/")
            conn.getresponse()
            conn.close()
            return True
        except OSError:
            time.sleep(0.2)
    return False


def main():
    srv = subprocess.Popen(
        [sys.executable, str(ROOT / "server" / "app.py"), str(PORT)],
        env={**__import__("os").environ, "SMOKE_PORT": str(PORT)},
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    try:
        if not _wait_ready():
            print("[smoke] 서버 기동 실패 — timeout")
            return 1

        passed = failed = 0
        results = []
        for name, fn in CASES:
            try:
                fn()
                results.append(("PASS", name))
                passed += 1
            except Exception as e:
                results.append(("FAIL", f"{name} → {e}"))
                failed += 1

        for status, label in results:
            mark = "✓" if status == "PASS" else "✗"
            print(f"  {mark} {label}")

        total = passed + failed
        overall = "PASS" if failed == 0 else "FAIL"
        print(f"[smoke] {overall} · {passed}/{total} passed")
        return 0 if failed == 0 else 1
    finally:
        srv.terminate()
        srv.wait()


if __name__ == "__main__":
    sys.exit(main())
