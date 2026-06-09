# 일촌 · Acceptance Criteria (EARS)

> 01_planning: 요구사항을 검증 가능한 EARS로 정제. 이 명세가 가드레일.

**AC-1** When 사용자가 타인에게 일촌을 신청하면, the system shall
pending 상태의 신청을 생성하고 status="requested"를 반환한다.

**AC-2** When 수신자가 일촌 신청을 수락하면, the system shall
양측 일촌 목록에 상대방을 추가한다 (양방향 관계).

**AC-3** When 수신자가 일촌 신청을 거절하면, the system shall
status="rejected"를 반환하고 양측 일촌 목록을 변경하지 않는다.

**AC-4** When 사용자가 일촌 목록을 조회하면, the system shall
수락된 일촌 전체를 반환한다.

**AC-5(방어)** When 사용자가 자기 자신·이미 일촌·pending 중복에 신청하면,
the system shall rejected를 반환한다.

## 검증 매핑

| AC | 테스트 |
| --- | --- |
| AC-1 | `tests/test_ilchon.py::test_ilchon_request` |
| AC-2 | `tests/test_ilchon.py::test_ilchon_accept` |
| AC-3 | `tests/test_ilchon.py::test_ilchon_reject` |
| AC-4 | `tests/test_ilchon.py::test_ilchon_list` |
| AC-5 | `tests/test_ilchon.py::test_ilchon_self/duplicate/already_friends` |
