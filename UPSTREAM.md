# Upstream

이 저장소는 hany202507/finance-ai-skills를 수정하지 않은 채 `upstream/finance-ai-skills/`에 두고, Cursor 팀 마켓플레이스용 어댑터만 `plugins/korean-finance/`에 둡니다. 원본 파일은 직접 고치지 않습니다.

## 원본

- 저장소: https://github.com/hany202507/finance-ai-skills
- 라이선스: MIT, © 2026 박상정 (Hany) (`upstream/finance-ai-skills/LICENSE`)
- 기준 커밋: `ca1d4aab9468171072ad215a189f8176b6f29ee9` (2026-12-21 05:30 KST, v0.35.1)
- SHA 파일: `upstream/SHA` (위 커밋과 같아야 한다)
- 원본의 스킬은 28개다(v0.35.0에서 엑셀검증-가이드 추가). 이 플러그인 어댑터는 그중 9개만 담는다(아래). 나머지(감사 스킬, 창업감면, 양도소득세 등)는 upstream 복사본에만 있다.

## 플러그인에 넣은 9개

| 한글 이름 | 어댑터 | 원본 경로 | 플러그인에 복사한 것(수정 없음) |
|---|---|---|---|
| 세법자문-회신 | `plugins/korean-finance/skills/tax-advisory-reply/` | `skills/세법자문-회신/` | references/, templates/, upstream-SKILL.md |
| 법령검토 | `plugins/korean-finance/skills/tax-law-review/` | `skills/법령검토/` | references/(분야 문서 포함), upstream-SKILL.md. 스크립트는 복사하지 않음(`LAW_OC`·네트워크) |
| 회계기준검토 | `plugins/korean-finance/skills/accounting-standards-review/` | `skills/회계기준검토/` | assets/, upstream-SKILL.md |
| 부가세신고서검토 | `plugins/korean-finance/skills/vat-return-review/` | `skills/부가세신고서검토/` | references/, rules/, scripts/, assets/, requirements.txt, upstream-SKILL.md |
| 매입매출장검토 | `plugins/korean-finance/skills/sales-purchase-ledger-review/` | `skills/매입매출장검토/` | rules/, scripts/, requirements.txt, upstream-SKILL.md |
| 급여대장 및 원천세신고 | `plugins/korean-finance/skills/payroll-withholding-tax/` | `skills/급여대장 및 원천세신고/` | references/, scripts/, 모듈/, requirements.txt, README, upstream-SKILL.md |
| 법인세-중소감면 | `plugins/korean-finance/skills/corporate-tax-sme-reduction/` | `skills/법인세-중소감면/` | references/, scripts/, examples/, requirements.txt, README, upstream-SKILL.md |
| 리스회계 | `plugins/korean-finance/skills/lease-accounting/` | `skills/리스회계/` | reference/, scripts/, requirements.txt, upstream-SKILL.md |
| 법인세-검토에이전트 | `plugins/korean-finance/skills/corporate-tax-review-agent/` | `skills/법인세-검토에이전트/` | 세율 YAML·분석 방법론만(`engine/ctax/wp/rates_*.yaml`, `rates_2025/`, `engine/ctax/ar/*.yaml`, references/, docs). 엔진 파이썬은 넣지 않음 |

어댑터 `SKILL.md`가 원본 설치 안내(가입, `LAW_OC`, 훅, gomdori)보다 우선한다.

## 갱신 방법 (수동)

원본이 바뀌었을 때만 사람이 실행한다. 매주 원본을 확인하는 일은 아래 「주간 자동 갱신」 워크플로가 맡는다. 원본을 자동으로 병합하는 루틴은 두지 않는다. 아래 「주간 자동 갱신」 워크플로는 초안 PR만 올리고, 병합은 사람이 한다.

1. 원본을 받아 새 커밋을 고른다.

   ```bash
   git clone https://github.com/hany202507/finance-ai-skills /tmp/finance-ai-skills
   git -C /tmp/finance-ai-skills checkout <새커밋SHA>
   git -C /tmp/finance-ai-skills rev-parse HEAD
   ```

2. `.git`을 빼고 `upstream/finance-ai-skills/`를 그 내용으로 교체한다.

   ```bash
   rm -rf upstream/finance-ai-skills
   mkdir -p upstream/finance-ai-skills
   cp -a /tmp/finance-ai-skills/. upstream/finance-ai-skills/
   rm -rf upstream/finance-ai-skills/.git
   ```

3. `upstream/SHA`와 이 문서의 기준 커밋을 새 SHA로 고친다. 날짜도 적는다.

4. 위에 적힌 복사 대상이 바뀌었으면, 그 파일만 표의 **어댑터** 경로(`plugins/korean-finance/skills/<슬러그>/`)에 **수정 없이** 다시 복사한다. 원본 폴더 이름(한글)으로 어댑터 폴더를 만들지 않는다. `references/upstream-SKILL.md`도 원본 `SKILL.md`로 교체한다. 어댑터 `SKILL.md`는 덮어쓰지 않는다.

5. 원본 스킬이 규칙·요율·도구 안내를 바꿨으면 차이를 읽고 어댑터에 필요한 부분만 손으로 반영한다. 요율 YAML은 내용을 고치지 말고, 어댑터에 주의(미확인 항목, 주석과 표의 불일치 등)만 적는다.

6. 커밋 메시지에 새 SHA를 적는다.

원본 LICENSE(MIT) 고지는 복사본과 함께 유지한다.

## 주간 자동 갱신 (초안 PR)

`.github/workflows/upstream-sync.yml`이 매주 월요일 09:37(KST)에, 그리고 수동 실행(`workflow_dispatch`)으로 원본(hany202507/finance-ai-skills)을 확인합니다. 바뀌었으면 `upstream-sync/auto` 브랜치로 **초안 PR 하나**를 열거나 갱신하고, 가짜 키·목 데이터로 돌린 검증 결과를 PR 본문에 붙입니다. 자동으로 병합하지 않습니다.

- 감지: `upstream/finance-ai-skills/` 전체를 원본 기본 브랜치 HEAD와 비교합니다. 기록된 SHA는 `upstream/SHA`입니다. 어댑터(`plugins/korean-finance/`) 안의 복사 파일과 `SKILL.md`는 고치지 않으니 PR에서 사람이 맞춥니다.
- 수동 실행에서 `force`를 켜면 변화가 없어도 검증만 돌립니다(PR은 변경이 있을 때만 생깁니다).
- 기본 토큰(`GITHUB_TOKEN`)으로 만든 PR은 다른 워크플로를 깨우지 않아 검증을 같은 워크플로 안에서 돌립니다. 이 PR에서 CI까지 돌리려면 저장소 시크릿 `UPSTREAM_SYNC_TOKEN`(PAT)을 넣습니다.
