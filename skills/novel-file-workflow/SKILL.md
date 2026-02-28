---
name: novel-file-workflow
description: File-driven long-form novel workflow with persistent context and chapter continuity. Use when Codex should continue writing or revising a novel from project files, auto-load canonical context files, and write outputs into fixed chapter paths.
---

# Novel File Workflow

Use this skill to write and revise novels through project files instead of one-off prompts.
Default style: conversation-first. Prefer context from the current user chat, and keep file context minimal.

## Default Paths

Use these defaults unless user explicitly overrides:
- project root: `projects/current-novel`
- context folder: `projects/current-novel/context`
- chapters folder: `projects/current-novel/chapters`
- revisions folder: `projects/current-novel/revisions`
- session packet: `projects/current-novel/context/session_chNNN.md`
- story state (optional but recommended): `context/story_state.md`

Chapter path conventions:
- outline: `chapters/chNNN_outline.md`
- draft: `chapters/chNNN_draft.md`
- revise request: `chapters/chNNN_revise.md`
- revision backup: `revisions/chNNN_rXX.md`

## Required Workflow

1. Ensure project scaffold exists.
- Run `scripts/init_project.py --project-root <path>` if files are missing.

2. Build session packet before writing/revising.
- Write mode: run `scripts/build_context_packet.py --project-root <path> --mode write --chapter <N>`
- Revise mode: run `scripts/build_context_packet.py --project-root <path> --mode revise --chapter <N>`

3. Load only relevant inputs.
- Always read generated session packet first.
- Do not read unrelated chapter files unless user requests.
- Treat current chat instructions as highest-priority source of truth.

4. Write output to fixed file targets.
- Write mode: overwrite `chapters/chNNN_draft.md`
- Revise mode: backup old draft to `revisions/chNNN_rXX.md`, then overwrite draft

5. Update continuity memory after each chapter.
- Update `context/story_state.md` with: key events, unresolved hooks, timeline changes, relationship changes.

## Output Rules

Write mode output order:
1. Chapter execution note (brief)
2. Full chapter draft text
3. Short chapter summary for memory update

Revise mode output order:
1. Revision strategy (3-5 bullets)
2. Full revised chapter text
3. Change log (what changed)
4. Updated summary for memory

## Safety

- Keep continuity consistent with canonical files.
- Refuse direct imitation of living authors.
- Do not copy copyrighted passages.
