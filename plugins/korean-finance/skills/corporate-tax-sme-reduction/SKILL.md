---
name: corporate-tax-sme-reduction
description: >-
  법인세-중소감면 — 조세특례제한법 제7조 중소기업특별세액감면의 적용 여부·감면율·한도를 판정하고 감면세액을 검토할 때 쓴다.
  "중소감면", "중소기업특별세액감면", "조특법 제7조", "세액감면신청서"가 나오면 쓴다. 규칙은 rules.yaml이 정본이고,
  스크립트는 요청이 있을 때만 로컬 입력으로 실행한다. 실무 참고용이다.
---

# 법인세-중소감면 (어댑터)

원본: finance-ai-skills `skills/법인세-중소감면/` (MIT, 기준 커밋 57297d1). 감면 비율·한도·업종 규칙은 `scripts/ctax/smereduce/rules.yaml`이 정본이다. 입력 항목은 `references/입력정의.md`. 원본 SKILL은 `references/upstream-SKILL.md`에 있다.

## 이 어댑터가 우선하는 규칙
- `ADAPTER.md`를 따른다. 조문 확인은 TaxDoctor(`korean-tax-plugin`, 가입 없음)와 법제처 MCP로 한다. 로컬 korean-law는 쓰지 않는다.
- **스크립트는 기본 꺼짐.** 사용자가 요청하고 로컬 입력 시트만 있을 때 엔진을 실행한다. `requirements.txt`의 `pywin32`는 **Windows 전용**이다. Linux에서는 엑셀·일부 PDF 채우기가 실패할 수 있으니, 계산 결과만 내고 서식 PDF는 「미작성」으로 둔다. 홈택스·세무 프로그램 업로드는 하지 않는다.
- 감면 업종·별표 3 번호는 사용자가 고른 값을 따르고, 엔진이 없거나 돌리지 않았으면 YAML 규칙으로만 설명하고 금액을 단정하지 않는다.
- 회사 사실은 검색어에 넣지 않는다. 답변은 실무 참고용이다.

## 라이선스
MIT 원본(© 2026 박상정)의 수정본이다. 고지는 플러그인 `UPSTREAM-LICENSE-MIT.txt`와 저장소 `LICENSE`에 있다.
