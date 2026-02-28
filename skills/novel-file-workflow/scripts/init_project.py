#!/usr/bin/env python3
import argparse
from pathlib import Path


DEFAULT_CONTEXT_FILES = {
    "story_state.md": (
        "# 故事状态（精简）\n"
        "## 当前主线\n"
        "- \n\n"
        "## 已发生关键事件\n"
        "- \n\n"
        "## 未回收伏笔\n"
        "- \n\n"
        "## 时间线变化\n"
        "- \n\n"
        "## 人物关系变化\n"
        "- \n"
    ),
}


def ensure_file(path: Path, content: str) -> None:
    if not path.exists():
        path.write_text(content, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Initialize novel file workflow project")
    parser.add_argument("--project-root", default="projects/current-novel")
    args = parser.parse_args()

    root = Path(args.project_root)
    context_dir = root / "context"
    chapters_dir = root / "chapters"
    revisions_dir = root / "revisions"

    context_dir.mkdir(parents=True, exist_ok=True)
    chapters_dir.mkdir(parents=True, exist_ok=True)
    revisions_dir.mkdir(parents=True, exist_ok=True)

    for file_name, content in DEFAULT_CONTEXT_FILES.items():
        ensure_file(context_dir / file_name, content)

    ensure_file(chapters_dir / "ch001_outline.md", "# 第1章大纲\n- 场景目标:\n- 结尾钩子:\n")
    ensure_file(chapters_dir / "ch001_draft.md", "# 第1章正文\n")
    ensure_file(chapters_dir / "ch001_revise.md", "# 第1章改稿要求\n- \n")

    print(root.as_posix())


if __name__ == "__main__":
    main()
