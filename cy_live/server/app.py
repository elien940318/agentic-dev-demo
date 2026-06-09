# -*- coding: utf-8 -*-
"""싸이월드 미니홈피 Flask 앱.

화면: Jinja2 템플릿 (CSS 포함 full-page).
API: /api/* JSON (테스트·외부 연동용).
screens.py 의 순수 HTML 조각은 parity 테스트 전용으로 분리 유지.
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from flask import Flask, jsonify, redirect, render_template, request, url_for

from server.contexts.minihompy.diary import DiaryService
from server.contexts.minihompy.guestbook import GuestbookService
from server.contexts.minihompy.ilchon import IlchonService

app = Flask(__name__)
app.template_folder = os.path.join(os.path.dirname(__file__), "templates")

# 인메모리 서비스 인스턴스
diary_svc = DiaryService()
gb_svc = GuestbookService()
ilchon_svc = IlchonService()

HOMPY_OWNER = "cy_user"


def _ctx():
    """모든 페이지 공통 레이아웃 변수."""
    return dict(
        diary_count=len(diary_svc.get_posts(HOMPY_OWNER, viewer=HOMPY_OWNER)),
        gb_count=len(gb_svc.read(HOMPY_OWNER, viewer=HOMPY_OWNER)),
        ilchon_count=len(ilchon_svc.list_ilchon(HOMPY_OWNER)),
    )


# ──────────────────────────── 화면 (브라우저) ────────────────────────────

@app.get("/")
def index():
    posts = diary_svc.get_posts(HOMPY_OWNER, viewer=HOMPY_OWNER)
    return render_template("main.html", active_tab="main", posts=posts, **_ctx())


@app.get("/diary/write")
def diary_write_page():
    posts = diary_svc.get_posts(HOMPY_OWNER, viewer=HOMPY_OWNER)
    return render_template("diary.html", active_tab="diary", posts=posts, **_ctx())


@app.post("/diary/write")
def diary_write_submit():
    title = request.form.get("title", "").strip()
    content = request.form.get("content", "")
    private = bool(request.form.get("private"))
    r = diary_svc.write(HOMPY_OWNER, title, content, private=private)
    posts = diary_svc.get_posts(HOMPY_OWNER, viewer=HOMPY_OWNER)
    msg = "글이 저장되었습니다!" if r.status == "created" else f"오류: {r.reason}"
    return render_template("diary.html", active_tab="diary", posts=posts,
                           msg=msg, ok=(r.status == "created"), **_ctx())


@app.get("/guestbook")
def guestbook_page():
    viewer = request.args.get("viewer", HOMPY_OWNER)
    entries = gb_svc.read(HOMPY_OWNER, viewer=viewer)
    return render_template("guestbook_page.html", active_tab="guestbook",
                           entries=entries, **_ctx())


@app.post("/guestbook")
def guestbook_submit():
    writer = request.form.get("writer", "").strip() or "익명"
    message = request.form.get("message", "").strip()
    secret = bool(request.form.get("secret"))
    r = gb_svc.write(HOMPY_OWNER, writer, message, secret=secret)
    entries = gb_svc.read(HOMPY_OWNER, viewer=HOMPY_OWNER)
    msg = "방명록을 남겼습니다!" if r.status == "written" else f"오류: {r.reason}"
    return render_template("guestbook_page.html", active_tab="guestbook",
                           entries=entries, msg=msg, ok=(r.status == "written"), **_ctx())


@app.get("/ilchon")
def ilchon_page():
    return render_template("ilchon_page.html", active_tab="ilchon",
                           ilchon_list=ilchon_svc.list_ilchon(HOMPY_OWNER), **_ctx())


@app.post("/ilchon/request")
def ilchon_request_submit():
    from_user = request.form.get("from_user", "").strip()
    message = request.form.get("message", "")
    r = ilchon_svc.request(from_user, HOMPY_OWNER, message)
    msg = f"{from_user} 님이 일촌을 신청했습니다!" if r.status == "requested" else f"오류: {r.reason}"
    return render_template("ilchon_page.html", active_tab="ilchon",
                           ilchon_list=ilchon_svc.list_ilchon(HOMPY_OWNER),
                           msg=msg, ok=(r.status == "requested"), **_ctx())


# ──────────────────────────── JSON API (/api/*) ────────────────────────────

@app.post("/api/diary")
def api_diary_write():
    body = request.get_json(force=True)
    r = diary_svc.write(
        body.get("owner", HOMPY_OWNER), body.get("title", ""),
        body.get("content", ""), private=body.get("private", False),
    )
    return jsonify({"status": r.status, "reason": r.reason,
                    "post_id": r.post.post_id if r.post else None,
                    "replay": r.replay}), (200 if r.status == "created" else 400)


@app.get("/api/diary/<owner>")
def api_diary_list(owner):
    viewer = request.args.get("viewer", owner)
    posts = diary_svc.get_posts(owner, viewer)
    return jsonify([{"post_id": p.post_id, "title": p.title,
                     "private": p.private, "comments": len(p.comments)} for p in posts])


@app.post("/api/diary/<post_id>/comment")
def api_diary_comment(post_id):
    body = request.get_json(force=True)
    r = diary_svc.add_comment(post_id, body.get("commenter", "guest"), body.get("text", ""))
    return jsonify({"status": r.status, "reason": r.reason}), (200 if r.status == "created" else 400)


@app.delete("/api/diary/<post_id>")
def api_diary_delete(post_id):
    r = diary_svc.delete(post_id, request.args.get("requester", ""))
    return jsonify({"status": r.status, "reason": r.reason}), (200 if r.status == "deleted" else 403)


@app.post("/api/guestbook/<hompy_owner>")
def api_guestbook_write(hompy_owner):
    body = request.get_json(force=True)
    r = gb_svc.write(hompy_owner, body.get("writer", "guest"),
                     body.get("message", ""), secret=body.get("secret", False))
    return jsonify({"status": r.status, "reason": r.reason,
                    "entry_id": r.entry.entry_id if r.entry else None}), (200 if r.status == "written" else 400)


@app.get("/api/guestbook/<hompy_owner>")
def api_guestbook_read(hompy_owner):
    viewer = request.args.get("viewer", hompy_owner)
    entries = gb_svc.read(hompy_owner, viewer)
    return jsonify([{"entry_id": e.entry_id, "writer": e.writer,
                     "message": e.message, "secret": e.secret, "reply": e.reply}
                    for e in entries])


@app.post("/api/guestbook/entry/<entry_id>/reply")
def api_guestbook_reply(entry_id):
    body = request.get_json(force=True)
    r = gb_svc.reply(entry_id, body.get("requester", ""), body.get("text", ""))
    return jsonify({"status": r.status, "reason": r.reason}), (200 if r.status == "replied" else 403)


@app.post("/api/ilchon/request")
def api_ilchon_request():
    body = request.get_json(force=True)
    r = ilchon_svc.request(body.get("from_user", ""), body.get("to_user", ""),
                           body.get("message", ""))
    return jsonify({"status": r.status, "reason": r.reason}), (200 if r.status == "requested" else 400)


@app.post("/api/ilchon/accept")
def api_ilchon_accept():
    body = request.get_json(force=True)
    r = ilchon_svc.accept(body.get("from_user", ""), body.get("to_user", ""))
    return jsonify({"status": r.status, "reason": r.reason}), (200 if r.status == "accepted" else 400)


@app.post("/api/ilchon/reject")
def api_ilchon_reject():
    body = request.get_json(force=True)
    r = ilchon_svc.reject(body.get("from_user", ""), body.get("to_user", ""))
    return jsonify({"status": r.status, "reason": r.reason})


@app.get("/api/ilchon/<user>")
def api_ilchon_list(user):
    return jsonify({"user": user, "ilchon": ilchon_svc.list_ilchon(user)})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5050))
    print(f"[cy_live] http://localhost:{port}")
    app.run(host="0.0.0.0", port=port, debug=True)
