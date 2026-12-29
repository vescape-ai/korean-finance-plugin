# 한국 세무·회계 플러그인: 박상정(Hany) finance-ai-skills wrap

**공개** Cursor 팀 마켓플레이스 플러그인이다. 작은 법인의 세무·회계 질문에 쓸 **참고 스킬 9개**를 묶는다. 원본은 [hany202507/finance-ai-skills](https://github.com/hany202507/finance-ai-skills)(MIT, © 2026 박상정)이고, 그 복사본은 수정하지 않는다. Cursor/Grok Bot에 맞게 바꾼 내용은 `plugins/korean-finance/skills/*/SKILL.md` 어댑터에만 있다.

이 플러그인은 TaxDoctor MCP 서버를 다시 넣지 않는다. 세법 조문·예규·판례는 함께 설치하는 [korean-tax-plugin](https://github.com/vescape-ai/korean-tax-plugin)(`korea-tax-law`, `https://mcp.taxdoctorai.com/mcp`, **인증 없음**)을 쓴다. 로컬 korean-law 서버는 넣지 않고, 이미 연결된 법제처 MCP로 대체한다.

답변은 **실무 참고용이며 세무·회계 자문이 아니다.**

원본 저장소의 새 커밋은 **매주 월요일 `.github/workflows/upstream-sync.yml`이 확인**해 초안 PR을 열고, 반영이 필요하면 `UPSTREAM.md` 절차로 어댑터를 맞춘다.

## 들어 있는 스킬 (9개)

| 스킬 | 어댑터 폴더 | 역할 |
|---|---|---|
| 세법자문-회신 | `plugins/korean-finance/skills/tax-advisory-reply/` | 세법 쟁점을 원문으로 검토해 회신 형식으로 쓴다 |
| 법령검토 | `plugins/korean-finance/skills/tax-law-review/` | 노무·상법·민법 등의 적용법을 정하고 조문·해석을 확인한다 |
| 회계기준검토 | `plugins/korean-finance/skills/accounting-standards-review/` | K-IFRS·일반·중소 회계기준 자문(문단 번호) |
| 부가세신고서검토 | `plugins/korean-finance/skills/vat-return-review/` | 부가세 신고서 초안을 장부와 대조한다 |
| 매입매출장검토 | `plugins/korean-finance/skills/sales-purchase-ledger-review/` | 매입매출장 이상을 검토한다 |
| 급여대장 및 원천세신고 | `plugins/korean-finance/skills/payroll-withholding-tax/` | 원천세·급여 요율과 신고 절차(스크립트는 선택) |
| 법인세-중소감면 | `plugins/korean-finance/skills/corporate-tax-sme-reduction/` | 조특법 제7조 감면 판정 참고(스크립트는 선택) |
| 리스회계 | `plugins/korean-finance/skills/lease-accounting/` | K-IFRS 1116 처리 순서(스크립트는 선택) |
| 법인세-검토에이전트 | `plugins/korean-finance/skills/corporate-tax-review-agent/` | 2025·2026 세율 YAML과 분석적 검토 방법만. 계산 엔진은 넣지 않았다 |

원본의 나머지 스킬(감사, 창업감면, 양도소득세 등)은 `upstream/`에만 있고 이 플러그인에는 없다.

## 설치 (대시보드에서 가져오기)

권한: Cursor Teams 또는 Enterprise의 팀 마켓플레이스를 관리할 수 있는 계정.

1. [Cursor Dashboard](https://cursor.com/dashboard) → **Plugins & MCPs**.
2. **Team marketplaces**에서 **New marketplace**.
3. **Import from a repository**에 이 저장소 URL을 붙인다.

   `https://github.com/vescape-ai/korean-finance-plugin`

   이미 `korean-tax-plugin`을 같은 방식으로 가져온 마켓플레이스가 있으면, 그 마켓에 **Add plugins from a repository**로 이 저장소를 추가하는 편이 낫다. Teams 플랜은 가져오는 팀 마켓플레이스가 1개다.
4. 비공개로만 보이거나 GitHub 접근을 요청하면 **Cursor GitHub App**에 이 저장소 권한을 허용한다. (이 저장소는 공개로 두는 것이 기본이다.)
5. 파싱된 플러그인 `korean-finance`(표시 이름: 한국 세무·회계 (박상정 finance-ai-skills wrap))를 확인하고 추가한다.
6. **Marketplace access**를 정한 뒤 저장한다. Cursor **Customize**에서 설치한다.
7. **korean-tax-plugin도 설치**한다. 없으면 세법 조문·예규 도구가 없다.

실행 중인 에이전트는 시작 당시 버전을 유지하므로, 설치·갱신 뒤에는 에이전트를 새로 시작한다.

이 플러그인에는 `mcp.json`이 없다. TaxDoctor를 여기에 중복으로 넣지 않기 때문이다.

## 설치 (Claude Code · Codex CLI)

### Claude Code

```text
/plugin marketplace add vescape-ai/korean-finance-plugin
/plugin install korean-finance@korean-finance-plugin
```

```bash
claude plugin marketplace add vescape-ai/korean-finance-plugin
claude plugin install korean-finance@korean-finance-plugin
```

### Codex CLI

```bash
codex plugin marketplace add vescape-ai/korean-finance-plugin
codex plugin add korean-finance@korean-finance-plugin
```

Codex CLI 안에서 `/plugins`로 설치할 수도 있으며, 설치 후 새 세션을 시작한다. 스킬 전용 플러그인이므로 그대로 동작하며, 세법 원문 조회가 필요하면 `korean-tax-plugin`을 함께 설치한다.

## 공통 규칙 (자세한 것은 `plugins/korean-finance/ADAPTER.md`)

- 원본의 「TaxDoctor 가입」, 로컬 korean-law, `LAW_OC`, `mcp.gomdori.app` 안내는 따르지 않는다.
- 훅은 포함하지 않는다.
- 스크립트는 기본 꺼짐. 사용자가 요청한 경우에만, 로컬 파일·오프라인으로 실행한다. `pywin32`는 Windows 전용이다.
- 검색어에 회사 사실·개인정보를 넣지 않는다.

## 원본 갱신

절차는 `UPSTREAM.md`에 있다. 매주 원본을 확인하는 것과, 실제 복사·커밋은 별개다.

## 저장소 구조

```
.cursor-plugin/marketplace.json
plugins/korean-finance/
  .cursor-plugin/plugin.json
  ADAPTER.md
  skills/<ascii-name>/SKILL.md   # 어댑터. 폴더·name은 소문자 ASCII (위 표)
  skills/<ascii-name>/references/upstream-SKILL.md  # 원본 SKILL (수정 없음)
upstream/finance-ai-skills/      # 원본 통째 복사 (수정 없음)
UPSTREAM.md
LICENSE
README.md
```

레이아웃은 Cursor 공식 플러그인 템플릿과 `vescape-ai/korean-tax-plugin`을 따른다.
