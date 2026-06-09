# -*- coding: utf-8 -*-
"""일촌: 신청·수락·거절·목록 (AC-1~5).

수락 시 양방향 관계 성립. 자기 자신·중복·기존 일촌 재신청 방어.
"""
from dataclasses import dataclass


@dataclass
class IlchonRequest:
    from_user: str
    to_user: str
    message: str = ""
    status: str = "pending"   # pending | accepted | rejected


@dataclass
class IlchonResult:
    status: str    # requested | accepted | rejected
    reason: str = ""


class IlchonService:
    def __init__(self):
        self._requests: dict[tuple, IlchonRequest] = {}
        self._ilchon: dict[str, set] = {}

    def request(self, from_user: str, to_user: str, message: str = "") -> IlchonResult:
        if from_user == to_user:
            return IlchonResult("rejected", "자기 자신에게 일촌 신청할 수 없습니다")
        if to_user in self._ilchon.get(from_user, set()):
            return IlchonResult("rejected", "이미 일촌 관계입니다")
        key = (from_user, to_user)
        if key in self._requests and self._requests[key].status == "pending":
            return IlchonResult("rejected", "이미 일촌 신청 중입니다")
        self._requests[key] = IlchonRequest(from_user, to_user, message)
        return IlchonResult("requested")

    def accept(self, from_user: str, to_user: str) -> IlchonResult:
        req = self._requests.get((from_user, to_user))
        if req is None or req.status != "pending":
            return IlchonResult("rejected", "처리할 일촌 신청이 없습니다")
        req.status = "accepted"
        self._ilchon.setdefault(from_user, set()).add(to_user)
        self._ilchon.setdefault(to_user, set()).add(from_user)
        return IlchonResult("accepted")

    def reject(self, from_user: str, to_user: str) -> IlchonResult:
        req = self._requests.get((from_user, to_user))
        if req is None or req.status != "pending":
            return IlchonResult("rejected", "처리할 일촌 신청이 없습니다")
        req.status = "rejected"
        return IlchonResult("rejected")

    def list_ilchon(self, user: str) -> list[str]:
        return sorted(self._ilchon.get(user, set()))
