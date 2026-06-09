# -*- coding: utf-8 -*-
"""통합 게이트 러너: build → proof → ui_parity → smoke 를 순서대로 실행한다.

모든 게이트가 통과해야 exit 0. 하나라도 실패하면 즉시 중단하고 exit 1.

사용:
    python3 sdd/99_toolchain/01_automation/run_all_gates.py
"""
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]

GATES = [
    ("build",      [sys.executable, "-m", "compileall", "-q", "server"]),
    ("proof",      [sys.executable, "proof/run_proof.py"]),
    ("ui_parity",  [sys.executable,
                    "sdd/99_toolchain/01_automation/run_ui_parity.py"]),
    ("smoke",      [sys.executable,
                    "sdd/99_toolchain/01_automation/run_smoke.py"]),
]


def main():
    print("=" * 50)
    print("  통합 게이트 검증")
    print("=" * 50)

    passed = []
    failed_gate = None

    for name, cmd in GATES:
        print(f"\n▶ [{name}]")
        result = subprocess.run(cmd, cwd=str(ROOT))
        if result.returncode == 0:
            passed.append(name)
            print(f"  → PASS")
        else:
            failed_gate = name
            print(f"  → FAIL (exit {result.returncode})")
            break

    print("\n" + "=" * 50)
    if failed_gate:
        print(f"  결과: FAIL  ({failed_gate} 실패, 이후 게이트 미실행)")
        print(f"  통과: {', '.join(passed) or '없음'}")
    else:
        names = ", ".join(g[0] for g in GATES)
        print(f"  결과: PASS  ({names})")
    print("=" * 50)

    return 0 if failed_gate is None else 1


if __name__ == "__main__":
    sys.exit(main())
