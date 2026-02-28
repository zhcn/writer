#!/usr/bin/env python3
import argparse
import re
from pathlib import Path
from typing import List, Optional


def chapter_path(chapters_dir: Path, chapter: int, suffix: str) -> Path:
    return chapters_dir / f"ch{chapter:03d}_{suffix}.md"


def read_text(path: Path, missing_hint: str = "(missing)") -> str:
    if not path.exists():
        return missing_hint
    return path.read_text(encoding="utf-8").strip() or "(empty)"


def chapter_no_from_draft(path: Path) -> Optional[int]:
    m = re.match(r"ch(\d+)_draft\.md$", path.name)
    if not m:
        return None
    return int(m.group(1))


def recent_drafts(chapters_dir: Path, current_chapter: int, n: int) -> List[Path]:
    drafts = []
    for p in chapters_dir.glob("ch*_draft.md"):
        no = chapter_no_from_draft(p)
        if no is not None and no < current_chapter:
            drafts.append((no, p))
    drafts.sort(key=lambda x: x[0])
    return [p for _, p in drafts[-n:]]


def main() -> None:
    parser = argparse.ArgumentParser(description="Build context packet for Codex novel workflow")
    parser.add_argument("--project-root", default="projects/current-novel")
    parser.add_argument("--mode", choices=["write", "revise"], required=True)
    parser.add_argument("--chapter", type=int, required=True)
    parser.add_argument("--recent", type=int, default=3)
    parser.add_argument("--state-file", default="story_state.md")
    args = parser.parse_args()

    root = Path(args.project_root)
    context_dir = root / "context"
    chapters_dir = root / "chapters"

    if not root.exists():
        raise FileNotFoundError(f"Project root not found: {root}")

    outline = chapter_path(chapters_dir, args.chapter, "outline")
    draft = chapter_path(chapters_dir, args.chapter, "draft")
    revise = chapter_path(chapters_dir, args.chapter, "revise")

    state_path = context_dir / args.state_file
    blocks = [
        "# Session Context Packet",
        f"- mode: {args.mode}",
        f"- chapter: {args.chapter}",
        "",
        "## Conversation-First Workflow Note",
        "- Prioritize user instructions from the current chat as first-order context.",
        "- Use story_state only as continuity guardrails, not as hard constraints.",
        "",
        f"## STORY STATE: {state_path.as_posix()}",
        read_text(
            state_path,
            missing_hint="(missing; create after this chapter with key facts, open hooks, timeline, relationship changes)",
        ),
        "",
    ]

    blocks.append("## Recent Chapter Drafts")
    for p in recent_drafts(chapters_dir, args.chapter, args.recent):
        blocks.append(f"### FILE: {p.as_posix()}")
        blocks.append(read_text(p))
        blocks.append("")

    blocks.append(f"## TARGET OUTLINE: {outline.as_posix()}")
    blocks.append(read_text(outline))
    blocks.append("")

    if args.mode == "revise":
        blocks.append(f"## CURRENT DRAFT: {draft.as_posix()}")
        blocks.append(read_text(draft))
        blocks.append("")
        blocks.append(f"## REVISION REQUEST: {revise.as_posix()}")
        blocks.append(read_text(revise))
        blocks.append("")

    out = context_dir / f"session_ch{args.chapter:03d}.md"
    out.write_text("\n".join(blocks).strip() + "\n", encoding="utf-8")
    print(out.as_posix())


if __name__ == "__main__":
    main()
