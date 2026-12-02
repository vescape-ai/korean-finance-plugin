---
name: tax-advisory-reply
description: >-
  세법자문-회신 — 세무·세법 쟁점을 TaxDoctor와 법제처 MCP 원문으로 검토해 결론·쟁점분석·실무해설·근거규정 네 절의 답변을 만들 때 쓴다.
  "세법자문", "세법검토", "세무 회신", "가산세", "경정청구", "예규·판례 확인"이 나오면 쓴다. 가입이나 로컬 법령 서버는 필요 없다.
  실무 참고용이며 세무대리가 아니다.
---

# 세법자문-회신 (어댑터)

원본: hany202507/finance-ai-skills `skills/세법자문-회신/` (MIT, © 박상정, 기준 커밋 57297d1). 회신 양식·근거 등급·가산세 스윕은 원본을 따른다. 원본 `SKILL.md`는 `references/upstream-SKILL.md`에 수정 없이 있다. **설치·훅·korean-law·가입 안내는 원본이 아니라 이 문서와 플러그인 `ADAPTER.md`가 우선한다.**

## 이 어댑터가 우선하는 규칙
- 같은 플러그인의 `ADAPTER.md`를 먼저 따른다. 도구는 고유 이름만으로 찾는다.
- **TaxDoctor는 `korean-tax-plugin`에서 온다.** 주소 `https://mcp.taxdoctorai.com/mcp`, **가입·API 키 없음.** 도구가 없으면 그 플러그인 설치를 안내한다.
- **로컬 korean-law, `LAW_OC`, gomdori, 훅은 쓰지 않는다.** 조문 대조·TaxDoctor에 없는 법령은 **법제처 MCP**로 한다. 원본의 `get_law_text`는 `get_article` / `get_law_as_of_date`, 부칙은 `get_upcoming_changes` 등, 내용 검색은 `search_law_text` / `search_articles_in_law`.
- `references/준비.md`의 가입·훅·로컬 서버 설치 절차는 따르지 않는다. 출처가 한쪽만 응답하면 원본 등급 규칙대로 ★★☆까지 쓰고, 둘 다 없으면 첫 줄에 「법령 원문 미검증」을 적는다.
- 회사 사실·개인정보는 검색어에 넣지 않는다. 답변은 실무 참고용이다.

## 방법
원본 `references/upstream-SKILL.md`의 검토 순서와 네 절 구성, `references/산출물-양식.md`, 가산세 쟁점이면 `references/가산세-스윕.md`를 읽고 따른다. `templates/리포트.html`은 사용자가 원할 때만 쓴다. 원본 「준비」 절과 도구 이름 접두사는 건너뛴다.

## 라이선스
MIT 원본(© 2026 박상정)의 수정본이다. 고지는 플러그인 `UPSTREAM-LICENSE-MIT.txt`와 저장소 `LICENSE`에 있다.
