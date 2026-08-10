#!/usr/bin/env python3
"""Validate the lightweight Agent Claws repository contract."""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path, PurePosixPath
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
ITEM_ROOTS = ("work", "life")
ITEM_NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FULL_GIT_SHA_RE = re.compile(r"^(?:[0-9a-fA-F]{40}|[0-9a-fA-F]{64})$")
MARKDOWN_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
INFO_FIELD_RE = re.compile(r"^-\s*([^：:]+)[：:]\s*(.*?)\s*$")
REQUIRED_ROOT_FILES = (
    "README.md",
    "AGENTS.md",
    "CLAUDE.md",
    "GEMINI.md",
    "CONTEXT.md",
    "CONTRIBUTING.md",
    "LICENSE",
)
VALID_TYPES = {"Skill", "Plugin"}
VALID_SOURCES = {"Original", "Upstream", "Adapted"}
VALID_PATCH_STATUSES = {"active", "upstreamed", "obsolete"}
ENTRY_CONTENT_DIRS = {"payload", "patches", "adapters"}


class Validation:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, path: Path | str, message: str) -> None:
        self.errors.append(f"{display_path(path)}: {message}")

    def warn(self, path: Path | str, message: str) -> None:
        self.warnings.append(f"{display_path(path)}: {message}")


def display_path(path: Path | str) -> str:
    candidate = Path(path)
    try:
        return candidate.resolve().relative_to(ROOT).as_posix()
    except (OSError, ValueError):
        return str(path)


def read_text(path: Path, result: Validation) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        result.error(path, f"cannot read as UTF-8: {exc}")
        return ""


def parse_info_fields(text: str) -> dict[str, str]:
    fields: dict[str, str] = {}
    in_info = False
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if line == "## 信息":
            in_info = True
            continue
        if in_info and line.startswith("## "):
            break
        if not in_info:
            continue
        match = INFO_FIELD_RE.match(line)
        if match:
            fields[match.group(1).strip()] = match.group(2).strip()
    return fields


def is_safe_relative_path(value: str) -> bool:
    decoded = unquote(value.strip())
    if not decoded or "\\" in decoded or "\x00" in decoded:
        return False
    if re.match(r"^[A-Za-z]:", decoded):
        return False
    candidate = PurePosixPath(decoded)
    return not candidate.is_absolute() and ".." not in candidate.parts


def normalize_upstream_url(value: str) -> str:
    normalized = value.strip().rstrip("/")
    if normalized.endswith(".git"):
        normalized = normalized[:-4]
    return normalized


def find_item_entries(result: Validation) -> list[Path]:
    entries: list[Path] = []
    for root_name in ITEM_ROOTS:
        item_root = ROOT / root_name
        if not item_root.exists():
            continue
        for readme in sorted(item_root.rglob("README.md")):
            relative_parts = readme.parent.relative_to(item_root).parts
            if any(part in ENTRY_CONTENT_DIRS for part in relative_parts[:-1]):
                continue
            if len(relative_parts) not in (1, 2):
                result.error(
                    readme,
                    "Item Entry must use one or two category levels before the Item directory",
                )
                continue
            entries.append(readme.parent)
    return entries


def validate_payload_boundaries(payload_dir: Path, result: Validation) -> None:
    payload_root = payload_dir.resolve()
    is_junction = getattr(os.path, "isjunction", lambda _path: False)
    for path in sorted(payload_dir.rglob("*")):
        if not (path.is_symlink() or is_junction(path)):
            continue
        if not path.exists():
            result.error(path, "payload contains a dangling link")
            continue
        resolved = path.resolve()
        try:
            resolved.relative_to(payload_root)
        except ValueError:
            result.error(path, "payload link or junction escapes the payload root")


def validate_skill_frontmatter(skill_md: Path, expected_name: str, result: Validation) -> None:
    text = read_text(skill_md, result)
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        result.error(skill_md, "SKILL.md must start with YAML frontmatter")
        return
    try:
        end = next(index for index, line in enumerate(lines[1:], 1) if line.strip() == "---")
    except StopIteration:
        result.error(skill_md, "SKILL.md frontmatter is not closed")
        return
    metadata: dict[str, str] = {}
    for line in lines[1:end]:
        if ":" in line:
            key, value = line.split(":", 1)
            metadata[key.strip()] = value.strip().strip("\"'")
    if metadata.get("name") != expected_name:
        result.error(
            skill_md,
            f"frontmatter name must equal Item Name '{expected_name}' for an Original Skill",
        )
    if not metadata.get("description"):
        result.error(skill_md, "frontmatter must contain a non-empty description")


def local_link_paths(markdown: Path, text: str) -> set[Path]:
    paths: set[Path] = set()
    for raw_target in MARKDOWN_LINK_RE.findall(text):
        target = raw_target.strip().strip("<>").split("#", 1)[0]
        if not target or target.startswith(("http://", "https://", "mailto:")):
            continue
        if "<" in target or ">" in target:
            continue
        paths.add((markdown.parent / unquote(target)).resolve())
    return paths


def validate_patch_notes(entry: Path, item_upstream: str, result: Validation) -> list[Path]:
    patches_dir = entry / "patches"
    notes = sorted(patches_dir.glob("*.md")) if patches_dir.is_dir() else []
    if not notes:
        result.error(entry, "Adapted Item must contain at least one Markdown Patch Note in patches/")
        return []
    required_sections = (
        "## 修改理念",
        "## 修改点",
        "## 适用性判断",
        "## 实施说明",
        "## 验证",
    )
    for note in notes:
        text = read_text(note, result)
        fields = parse_info_fields(text)
        for key in ("状态", "上游", "基准提交", "目标路径"):
            if not fields.get(key):
                result.error(note, f"Patch Note is missing required field '{key}'")
        status = fields.get("状态")
        if status and status not in VALID_PATCH_STATUSES:
            result.error(note, f"invalid Patch Note status '{status}'")
        note_upstream = fields.get("上游")
        if note_upstream and normalize_upstream_url(note_upstream) != normalize_upstream_url(item_upstream):
            result.error(note, "Patch Note upstream must match the Item upstream")
        baseline = fields.get("基准提交")
        if baseline and not FULL_GIT_SHA_RE.fullmatch(baseline):
            result.error(note, "Patch Note baseline must be a full 40 or 64 character Git commit SHA")
        target_path = fields.get("目标路径")
        if target_path and not is_safe_relative_path(target_path):
            result.error(note, "Patch Note target must be a safe relative path")
        for section in required_sections:
            if section not in text:
                result.error(note, f"Patch Note is missing section '{section}'")
    return notes


def validate_item(entry: Path, seen_names: dict[str, Path], root_readme: str, result: Validation) -> None:
    item_name = entry.name
    readme = entry / "README.md"
    text = read_text(readme, result)
    fields = parse_info_fields(text)
    linked_paths = local_link_paths(readme, text)

    if not ITEM_NAME_RE.fullmatch(item_name) or len(item_name) > 64:
        result.error(entry, "Item Name must be lowercase hyphen-case and at most 64 characters")
    previous = seen_names.get(item_name)
    if previous is not None:
        result.error(entry, f"Item Name duplicates {display_path(previous)}")
    else:
        seen_names[item_name] = entry

    item_type = fields.get("类型")
    source = fields.get("来源")
    if item_type not in VALID_TYPES:
        result.error(readme, "field '类型' must be Skill or Plugin")
    if source not in VALID_SOURCES:
        result.error(readme, "field '来源' must be Original, Upstream, or Adapted")
    if item_type == "Plugin" and not fields.get("目标宿主"):
        result.error(readme, "Plugin Item must declare a non-empty '目标宿主'")

    relative_entry = entry.relative_to(ROOT).as_posix()
    if f"./{relative_entry}/" not in root_readme and f"({relative_entry}/" not in root_readme:
        result.error(entry, "root README.md index does not link to this Item Entry")

    patch_files = list(entry.rglob("*.patch"))
    for patch_file in patch_files:
        result.error(patch_file, "standalone .patch files are not allowed; use a Markdown Patch Note")

    payload_dir = entry / "payload" / item_name
    if source == "Original":
        if not payload_dir.is_dir():
            result.error(entry, f"Original Item must contain payload/{item_name}/")
        else:
            validate_payload_boundaries(payload_dir, result)
            if item_type == "Skill":
                skill_md = payload_dir / "SKILL.md"
                if not skill_md.is_file():
                    result.error(payload_dir, "Original Skill payload must contain SKILL.md at its root")
                else:
                    validate_skill_frontmatter(skill_md, item_name, result)
    elif source in {"Upstream", "Adapted"}:
        for key in ("上游", "上游路径", "许可证"):
            if not fields.get(key):
                result.error(readme, f"{source} Item is missing required field '{key}'")
        upstream_path = fields.get("上游路径")
        if upstream_path and not is_safe_relative_path(upstream_path):
            result.error(readme, "field '上游路径' must be a safe relative path")
        if (entry / "payload").exists():
            result.error(entry / "payload", f"{source} Item must not store an upstream payload copy")

    if source == "Adapted":
        for note in validate_patch_notes(entry, fields.get("上游", ""), result):
            if note.resolve() not in linked_paths:
                result.error(note, "Patch Note must be linked from the Item README.md")
    elif (entry / "patches").exists():
        result.error(entry / "patches", "patches/ is only valid for an Adapted Item")

    adapters_dir = entry / "adapters"
    if adapters_dir.is_dir():
        for adapter in sorted(adapters_dir.glob("*.md")):
            if adapter.resolve() not in linked_paths:
                result.error(adapter, "Host Adapter must be linked from the Item README.md")


def validate_root_index(root_readme_path: Path, root_readme: str, entries: list[Path], result: Validation) -> None:
    known_entries = {entry.resolve() for entry in entries}
    for target in local_link_paths(root_readme_path, root_readme):
        try:
            relative = target.relative_to(ROOT)
        except ValueError:
            continue
        if not relative.parts or relative.parts[0] not in ITEM_ROOTS:
            continue
        candidate = target.parent if target.name == "README.md" else target
        if candidate not in known_entries:
            result.error(root_readme_path, f"index link does not point to a valid Item Entry: {relative.as_posix()}")


def validate_markdown_links(result: Validation) -> None:
    for markdown in sorted(ROOT.rglob("*.md")):
        text = read_text(markdown, result)
        for raw_target in MARKDOWN_LINK_RE.findall(text):
            target = raw_target.strip().strip("<>").split("#", 1)[0]
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            if "<" in target or ">" in target:
                continue
            if target in {"../../issues", "../../pulls"}:
                continue
            resolved = (markdown.parent / unquote(target)).resolve()
            try:
                resolved.relative_to(ROOT)
            except ValueError:
                result.error(markdown, f"local link escapes the repository: {raw_target}")
                continue
            if not resolved.exists():
                result.error(markdown, f"broken local link: {raw_target}")


def validate_root(result: Validation) -> None:
    for filename in REQUIRED_ROOT_FILES:
        path = ROOT / filename
        if not path.is_file():
            result.error(path, "required root file is missing")

    for bridge_name in ("CLAUDE.md", "GEMINI.md"):
        bridge = ROOT / bridge_name
        if bridge.is_file() and read_text(bridge, result).strip() != "@AGENTS.md":
            result.error(bridge, "bridge file must contain only '@AGENTS.md'")

    for obsolete_dir in ("catalog", "skills", "plugins", "originals"):
        path = ROOT / obsolete_dir
        if path.exists():
            result.error(path, "parallel content trees are not allowed; use unified Item Entries")


def main() -> int:
    result = Validation()
    validate_root(result)

    root_readme_path = ROOT / "README.md"
    root_readme = read_text(root_readme_path, result) if root_readme_path.is_file() else ""
    entries = find_item_entries(result)
    seen_names: dict[str, Path] = {}
    for entry in entries:
        validate_item(entry, seen_names, root_readme, result)

    validate_root_index(root_readme_path, root_readme, entries, result)

    if not entries:
        result.warn(ROOT, "no Item Entries found yet; this is valid for the initial skeleton")

    validate_markdown_links(result)

    for warning in result.warnings:
        print(f"WARNING: {warning}")
    for error in result.errors:
        print(f"ERROR: {error}")

    if result.errors:
        print(f"Validation failed with {len(result.errors)} error(s).")
        return 1
    print(f"Validation passed: {len(entries)} Item Entry/Entries checked.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
