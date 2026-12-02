#!/usr/bin/env python3
"""어댑터 스킬 이름·JSON·UPSTREAM.md 어댑터 경로를 검사한다.

저장소 루트에서 실행한다.

    python3 scripts/check_skill_names.py

통과하면 0, 어긋나면 1을 반환한다. PyYAML이 필요하다.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("PyYAML이 필요합니다.", file=sys.stderr)
    raise SystemExit(1)

ROOT = Path(__file__).resolve().parents[1]
NAME_RE_SOURCE = r"^[a-z0-9]+(-[a-z0-9]+)*$"
NAME_RE = re.compile(NAME_RE_SOURCE)
DESCRIPTION_MAX = 1024
SKIP_DIRS = {".git", "node_modules", ".venv", "venv"}


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def frontmatter(text: str, path: Path) -> dict:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError(f"{path}: frontmatter 시작(---)이 없습니다.")
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            data = yaml.safe_load("\n".join(lines[1:index])) or {}
            if not isinstance(data, dict):
                raise ValueError(f"{path}: frontmatter가 매핑이 아닙니다.")
            return data
    raise ValueError(f"{path}: frontmatter 끝(---)이 없습니다.")


def check_skills(errors: list[str]) -> int:
    skills = sorted(ROOT.glob("plugins/*/skills/*/SKILL.md"))
    if not skills:
        fail(errors, "plugins/*/skills/*/SKILL.md 가 없습니다.")
        return 0
    for path in skills:
        folder = path.parent.name
        try:
            meta = frontmatter(path.read_text(encoding="utf-8"), path)
        except Exception as exc:  # noqa: BLE001 — 검사 스크립트는 원인을 모아 보고한다.
            fail(errors, str(exc))
            continue
        name = meta.get("name")
        description = meta.get("description")
        if not isinstance(name, str) or NAME_RE.fullmatch(name) is None:
            fail(errors, f"{path}: name이 {NAME_RE_SOURCE} 와 맞지 않습니다: {name!r}")
        elif name != folder:
            fail(errors, f"{path}: name {name!r} 이 폴더 {folder!r} 와 다릅니다.")
        if not isinstance(description, str) or not description.strip():
            fail(errors, f"{path}: description이 비어 있거나 문자열이 아닙니다.")
        elif len(description) > DESCRIPTION_MAX:
            fail(
                errors,
                f"{path}: description이 {len(description)}자입니다. 한도는 {DESCRIPTION_MAX}자입니다.",
            )
        else:
            print(f"skill {name}: description {len(description)}자")
    return len(skills)


def check_json(errors: list[str]) -> int:
    count = 0
    for path in sorted(ROOT.rglob("*.json")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        count += 1
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            fail(errors, f"{path.relative_to(ROOT)}: JSON 파싱 실패: {exc}")
    if count == 0:
        fail(errors, "JSON 파일이 없습니다.")
    return count


def adapter_column_paths(text: str) -> list[str]:
    """UPSTREAM.md 표에서 머리글이 정확히 '어댑터'인 칸의 백틱 경로를 읽는다."""
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if "어댑터" not in cells:
            continue
        column = cells.index("어댑터")
        if index + 1 >= len(lines) or not re.match(r"^\|\s*-+", lines[index + 1]):
            raise ValueError("어댑터 머리글 다음 줄이 표 구분선이 아닙니다.")
        paths: list[str] = []
        for row in lines[index + 2 :]:
            if not row.startswith("|"):
                break
            cols = [cell.strip() for cell in row.strip().strip("|").split("|")]
            if column >= len(cols):
                raise ValueError(f"어댑터 칸이 없는 행: {row}")
            found = re.findall(r"`([^`]+)`", cols[column])
            if not found:
                raise ValueError(f"어댑터 칸에 경로가 없습니다: {cols[column]}")
            paths.extend(found)
        if not paths:
            raise ValueError("어댑터 칸 경로가 비어 있습니다.")
        return paths
    raise ValueError("UPSTREAM.md에서 어댑터 열을 찾지 못했습니다.")


def check_upstream_paths(errors: list[str]) -> int:
    doc = ROOT / "UPSTREAM.md"
    try:
        paths = adapter_column_paths(doc.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        fail(errors, str(exc))
        return 0
    for raw in paths:
        target = ROOT / raw
        if not target.exists():
            fail(errors, f"어댑터 경로가 없습니다: {raw}")
        elif not target.is_dir():
            fail(errors, f"어댑터 경로가 디렉터리가 아닙니다: {raw}")
    return len(paths)


def main() -> int:
    errors: list[str] = []
    skill_count = check_skills(errors)
    json_count = check_json(errors)
    path_count = check_upstream_paths(errors)
    if errors:
        print(f"실패 {len(errors)}건", file=sys.stderr)
        for item in errors:
            print(f"- {item}", file=sys.stderr)
        return 1
    print(
        f"통과: 스킬 {skill_count}개, JSON {json_count}개, 어댑터 경로 {path_count}개"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
