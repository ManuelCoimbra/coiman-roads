# Documentation Index and Dependency Register

This file is retained as a compatibility pointer. The canonical documentation index is [docs/README.md](README.md). Claude Code should use the [task-specific reading guide](development/task-guides/README.md).

The documentation is organised by project, architecture, product, domain, data, quality, planning and development. Large source inventories and milestone registers are split into focused files. Load only the files needed for the current task.

When adding, moving or splitting a canonical document:
1. Update docs/README.md.
2. Update the relevant folder README.
3. Update the Claude task guide if task routing changes.
4. Update CLAUDE.md only when a global project rule or routing rule changes.
5. Check every relative link affected by the change.

Keep one canonical owner for each requirement. Other documents should link to that owner rather than repeat its detailed requirements. Indexes are navigation aids, not substitute specifications.
