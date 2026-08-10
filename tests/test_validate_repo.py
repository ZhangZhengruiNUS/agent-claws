from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


class RepositoryValidatorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.fixture_root = Path(self.temporary_directory.name) / "agent-claws"
        shutil.copytree(
            REPOSITORY_ROOT,
            self.fixture_root,
            ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc"),
        )
        for item_root in ("work", "life"):
            shutil.rmtree(self.fixture_root / item_root, ignore_errors=True)
        readme = self.fixture_root / "README.md"
        text = readme.read_text(encoding="utf-8")
        index_start = text.index("## 收藏索引")
        next_section = text.index("\n## ", index_start + 1)
        readme.write_text(
            text[:index_start]
            + "## 收藏索引\n\n当前测试夹具不包含正式 Item。\n"
            + text[next_section:],
            encoding="utf-8",
        )

    def tearDown(self) -> None:
        self.temporary_directory.cleanup()

    def write(self, relative_path: str, content: str) -> None:
        path = self.fixture_root / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def run_validator(self) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, "scripts/validate_repo.py"],
            cwd=self.fixture_root,
            capture_output=True,
            check=False,
            text=True,
            encoding="utf-8",
        )

    def add_index_links(self, *paths: str) -> None:
        readme = self.fixture_root / "README.md"
        links = "\n".join(f"- [{Path(path).name}](./{path}/)" for path in paths)
        readme.write_text(
            readme.read_text(encoding="utf-8") + "\n" + links + "\n",
            encoding="utf-8",
        )

    def test_accepts_original_upstream_and_adapted_entries(self) -> None:
        self.write(
            "work/writing/original-skill/README.md",
            """# Original Skill

## 信息

- 类型：Skill
- 来源：Original
""",
        )
        self.write(
            "work/writing/original-skill/payload/original-skill/SKILL.md",
            """---
name: original-skill
description: A portable test skill.
---

# Original Skill
""",
        )
        self.write(
            "work/writing/original-skill/payload/original-skill/references/README.md",
            "# Runtime reference\n",
        )
        self.write(
            "life/upstream-skill/README.md",
            """# Upstream Skill

## 信息

- 类型：Skill
- 来源：Upstream
- 上游：https://github.com/example/upstream
- 上游路径：skills/upstream-skill
- 许可证：MIT
""",
        )
        self.write(
            "work/development/adapted-plugin/README.md",
            """# Adapted Plugin

## 信息

- 类型：Plugin
- 来源：Adapted
- 上游：https://github.com/example/plugin
- 上游路径：plugins/adapted-plugin
- 许可证：Apache-2.0
- 目标宿主：example-agent

## 可选修改

- [Safer defaults](./patches/safer-defaults.md)
""",
        )
        self.write(
            "work/development/adapted-plugin/patches/safer-defaults.md",
            """# Safer Defaults

## 信息

- 状态：active
- 上游：https://github.com/example/plugin
- 基准提交：0123456789abcdef0123456789abcdef01234567
- 目标路径：plugin.json

## 修改理念

Prefer explicit activation.

## 修改点

Disable implicit activation.

## 适用性判断

Skip when upstream already defaults to explicit activation.

## 实施说明

Edit the matching field in the current manifest.

## 验证

Confirm the plugin remains inactive until invoked.
""",
        )
        self.add_index_links(
            "work/writing/original-skill",
            "life/upstream-skill",
            "work/development/adapted-plugin",
        )

        completed = self.run_validator()

        self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)
        self.assertIn("Validation passed: 3 Item Entry/Entries checked.", completed.stdout)

        patch_note = self.fixture_root / "work/development/adapted-plugin/patches/safer-defaults.md"
        patch_note.write_text(
            patch_note.read_text(encoding="utf-8").replace(
                "https://github.com/example/plugin",
                "https://github.com/example/different-plugin",
                1,
            ),
            encoding="utf-8",
        )
        mismatched = self.run_validator()
        self.assertEqual(mismatched.returncode, 1, mismatched.stdout + mismatched.stderr)
        self.assertIn("Patch Note upstream must match the Item upstream", mismatched.stdout)

    def test_rejects_adapted_entry_without_patch_note(self) -> None:
        self.write(
            "work/broken-adaptation/README.md",
            """# Broken Adaptation

## 信息

- 类型：Skill
- 来源：Adapted
- 上游：https://github.com/example/upstream
- 上游路径：skills/broken-adaptation
- 许可证：MIT
""",
        )
        self.add_index_links("work/broken-adaptation")

        completed = self.run_validator()

        self.assertEqual(completed.returncode, 1, completed.stdout + completed.stderr)
        self.assertIn("must contain at least one Markdown Patch Note", completed.stdout)

    def test_rejects_index_link_to_non_item_directory(self) -> None:
        self.write("work/not-an-item/placeholder.txt", "not an Item Entry\n")
        self.add_index_links("work/not-an-item")

        completed = self.run_validator()

        self.assertEqual(completed.returncode, 1, completed.stdout + completed.stderr)
        self.assertIn("index link does not point to a valid Item Entry", completed.stdout)

    def test_rejects_plugin_without_target_host(self) -> None:
        self.write(
            "work/upstream-plugin/README.md",
            """# Upstream Plugin

## 信息

- 类型：Plugin
- 来源：Upstream
- 上游：https://github.com/example/plugin
- 上游路径：plugins/upstream-plugin
- 许可证：MIT
""",
        )
        self.add_index_links("work/upstream-plugin")

        completed = self.run_validator()

        self.assertEqual(completed.returncode, 1, completed.stdout + completed.stderr)
        self.assertIn("must declare a non-empty '目标宿主'", completed.stdout)


if __name__ == "__main__":
    unittest.main()
