---
name: sales-purchase-ledger-review
description: >-
  매입매출장검토 — 매입매출장에서 불공제·계정 오류 등 이상을 검토할 때 쓴다. "매입매출장 검토", "불공제 매입", "부가세 장부 점검"이
  나오면 쓴다. 스크립트는 요청이 있을 때만 로컬 엑셀로 오프라인 실행한다. 실무 참고용이다.
---

# 매입매출장검토 (어댑터)

원본: finance-ai-skills `skills/매입매출장검토/` (MIT, 기준 커밋 57297d1). 진단 항목과 임계값은 `rules/`가 정본이다. 원본 SKILL은 `references/upstream-SKILL.md`에 있다.

## 이 어댑터가 우선하는 규칙
- `ADAPTER.md`를 따른다. 세법 해석이 필요하면 TaxDoctor(`korean-tax-plugin`)와 법제처 MCP를 쓴다. 가입·로컬 korean-law는 쓰지 않는다.
- **스크립트는 기본 꺼짐.** 사용자가 요청하고 로컬 엑셀만 있을 때 `scripts/review.py` 등을 실행한다. 더존·위하고 로그인은 하지 않는다. 의존은 openpyxl, 오프라인 가능.
- 스크립트 없이 볼 때는 `rules/진단항목.csv` 등을 기준으로 검토하고, 자동 검출을 하지 못했음을 밝힌다.
- 회사 사실은 검색어에 넣지 않는다. 답변은 실무 참고용이다.

## 라이선스
MIT 원본(© 2026 박상정)의 수정본이다. 고지는 플러그인 `UPSTREAM-LICENSE-MIT.txt`와 저장소 `LICENSE`에 있다.
