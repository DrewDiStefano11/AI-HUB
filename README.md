# AI Hub

AI Hub is planned as a data-driven, interactive isometric pixel-art office and visual interface for a future multi-agent AI system. **Task 000 has organized and audited the source repository; the interactive application is not implemented.**

The immutable visual master is [`assets/base/office-master.png`](assets/base/office-master.png), an 8192 × 5460 PNG. Markup PDFs are lower-resolution semantic references; they require validated transforms into the master world and must never be shown as production artwork.

## Start here

Read [`AGENTS.md`](AGENTS.md) before any work, followed by the [planning standard](.agent/PLANS.md), [Task 000 audit](.agent/plans/000-repository-audit.md), [project overview](docs/PROJECT_OVERVIEW.md), [repository inventory](docs/REPOSITORY_INVENTORY.md), [markup legend](docs/AI_HUB_MARKUP_LEGEND.md), [alignment report](docs/MARKUP_ALIGNMENT_REPORT.md), [door access](docs/DOOR_ACCESS.csv), [interactions](docs/INTERACTIONS.md), and [animation manifest](docs/ANIMATION_MANIFEST.md).

Source-of-truth order is user-confirmed meaning, clean master appearance, corrected legend and markups, door/interactions/animation specifications, approved structured data, then code. Do not modify, annotate, resize, or replace the master.

The next recommended task after review and merge is **Phase 001 — Static Office Viewer and Coordinate Foundation**. It must not prematurely add final geometry, pathfinding, access runtime, agents, or animation.
