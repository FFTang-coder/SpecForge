#!/usr/bin/env python3
"""校验 skills/ 目录下所有 Skill 的结构、frontmatter 与引用一致性。"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"

errors: list[str] = []
warnings: list[str] = []


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---"):
        return {}
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}
    data: dict[str, str] = {}
    for line in parts[1].strip().splitlines():
        if ":" in line:
            key, _, value = line.partition(":")
            data[key.strip()] = value.strip().strip('"').strip("'")
    return data


def check_skill(skill_dir: Path) -> None:
    name = skill_dir.name
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        errors.append(f"[{name}] 缺少 SKILL.md")
        return

    text = skill_md.read_text(encoding="utf-8")
    fm = parse_frontmatter(text)

    if not fm.get("name"):
        errors.append(f"[{name}] SKILL.md 缺少 frontmatter name")
    elif fm["name"] != name:
        errors.append(f"[{name}] frontmatter name='{fm['name']}' 与目录名不一致")
    if not fm.get("description"):
        errors.append(f"[{name}] SKILL.md 缺少 frontmatter description")

    # 引用的 assets 文件必须存在
    for rel in sorted(set(re.findall(r"assets/[\w\-./]+\.md", text))):
        if not (skill_dir / rel).exists():
            errors.append(f"[{name}] 引用的模板不存在: {rel}")

    # 不允许使用单数 spec/ 路径
    if re.search(r"(?<![A-Za-z])spec/", text):
        errors.append(f"[{name}] 使用了不规范路径 spec/（应为 specs/）")

    # 本地 markdown 链接必须指向存在文件
    for target in re.findall(r"\]\(([^)]+)\)", text):
        if re.match(r"^(https?:|mailto:|#)", target):
            continue
        if not (skill_dir / target).exists():
            errors.append(f"[{name}] 本地链接失效: {target}")

    # 模板目录下至少有一个模板
    assets = skill_dir / "assets"
    if not assets.is_dir():
        warnings.append(f"[{name}] 没有 assets/ 模板目录")


def main() -> int:
    if not SKILLS_DIR.is_dir():
        print("未找到 skills/ 目录", file=sys.stderr)
        return 1

    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    if not skill_dirs:
        errors.append("skills/ 下没有任何 Skill")

    for d in skill_dirs:
        check_skill(d)

    # specs 模板路径检查
    for spec in sorted((ROOT / "specs").glob("*.md")):
        if re.search(r"(?<![A-Za-z])spec/", spec.read_text(encoding="utf-8")):
            errors.append(f"[specs/{spec.name}] 使用了不规范路径 spec/（应为 specs/）")

    print(f"检查 {len(skill_dirs)} 个 Skill")
    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"ERROR {e}")

    if errors:
        print(f"\n失败：{len(errors)} 个错误")
        return 1
    print("通过：结构、frontmatter、模板与路径引用均一致")
    return 0


if __name__ == "__main__":
    sys.exit(main())