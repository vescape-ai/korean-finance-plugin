---
name: lease-accounting
description: >-
  리스회계 — 임대차계약으로 K-IFRS 1116 사용권자산·리스부채를 처리하고 전표 엑셀을 검토할 때 쓴다. "리스회계",
  "1116", "사용권자산", "리스부채 상각"이 나오면 쓴다. 계산 스크립트는 요청이 있을 때만 로컬 자료로
  오프라인 실행한다. 실무 참고용이다.
---

# 리스회계 (어댑터)

원본: finance-ai-skills `skills/리스회계/` (MIT, 기준 커밋 57297d1). 회계 모델은 `reference/회계모델.md`, 원본 SKILL은 `references/upstream-SKILL.md`에 있다.

## 이 어댑터가 우선하는 규칙
- `ADAPTER.md`를 따른다. 기준서 문단 판단은 `회계기준검토` 스킬과 같고, 외감법 등 법령은 법제처 MCP로 확인한다.
- **스크립트는 기본 꺼짐.** 사용자가 요청하고 로컬 계약서·가정값만 있을 때 `scripts/lease_engine.py` 등을 실행한다. 네트워크는 쓰지 않는다. 의존은 openpyxl, python-dateutil, formulas, python-docx, pypdf. `pywin32`는 없다.
- 할인율·갱신·단기리스 면제 등 핵심 가정은 사용자가 확정하기 전에는 단정하지 않고 가정 표로 드러낸다.
- 회사 사실은 검색어에 넣지 않는다. 답변은 실무 참고용이다.

## 라이선스
MIT 원본(© 2026 박상정)의 수정본이다. 고지는 플러그인 `UPSTREAM-LICENSE-MIT.txt`와 저장소 `LICENSE`에 있다.
