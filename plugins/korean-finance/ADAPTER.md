# 어댑터 공통 규칙

이 플러그인의 스킬 `SKILL.md`가 원본 `references/upstream-SKILL.md`와 참고 문서보다 우선한다. 원본 파일은 수정하지 않았다.

1. **도구는 고유 이름만으로 찾는다.** 접두사(`mcp__…__`, `plugin-…`)는 환경마다 다르므로 무시한다.
2. **TaxDoctor는 이 플러그인에 없다.** [korean-tax-plugin](https://github.com/vescape-ai/korean-tax-plugin)을 함께 설치한다. MCP 서버 이름은 `korea-tax-law`, 주소는 `https://mcp.taxdoctorai.com/mcp`이다. **가입·로그인·API 키가 필요 없다.** 원본이 `taxdoctorai.com`에서 가입하라고 한 안내는 따르지 않는다. TaxDoctor 도구가 없으면 사용자에게 korean-tax-plugin 설치를 안내하고, 세법 조문은 법제처 MCP만으로 이어서 등급을 한 단계 낮춘다(★★☆).
3. **로컬 `korean-law` Node 서버, `LAW_OC`, `open.law.go.kr` 가입, `mcp.gomdori.app` 주소는 쓰지 않는다.** 그 역할은 이미 연결된 **법제처 공식 MCP**가 한다. (Grok Bot에서는 네임스페이스가 `dashboard-team-30638137-법제처 국가법령정보센터`인 경우가 있다.) 원본의 `get_law_text`·`effective_date`는 `get_article` / `get_law_as_of_date`, 부칙은 `get_upcoming_changes` 등, 내용 검색은 `search_law_text` / `search_articles_in_law`로 대응한다. 인자는 도구 스키마를 확인한다. 법제처는 국세청 예규 본문을 주지 않는다.
4. **훅(`hooks/tax-source-guard.mjs`)은 이 플러그인에 없다.** 세법 해석은 근거 원문을 조회한 뒤에만 적는다.
5. **스크립트는 기본 꺼짐.** 사용자가 명시적으로 요청하고, 사용자가 준 로컬 파일만 쓰며, 네트워크·외부 로그인(홈택스·위하고·더존·법제처 OC·Google Drive)이 없을 때만 실행한다. `pywin32`는 Windows 전용이다. Linux 박스에서는 엑셀 재계산을 건너뛴다(`--재계산생략` 등).
6. **개인정보.** 회사명·거래처·금액·주민번호·사업자번호를 TaxDoctor `search_articles` 실무 용어 검색어나 법제처 검색어에 넣지 않는다.
7. 답변은 **실무 참고용이며 세무·회계 자문이 아니다.**
