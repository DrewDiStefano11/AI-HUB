# Task 000 — Repository Audit and Organization

Status: ready_for_review
Plan ID: 000
Created / Last Updated: 2026-07-23
Branch: `codex/perform-repository-audit-and-organization`
Pull Request: `#6 — https://github.com/DrewDiStefano11/AI-HUB/pull/6`
PR state: open draft
PR base: `main`

## Executive Summary and Goal

Task 000 verified, classified, and safely organized the user-supplied AI Hub sources so a future session can work without chat history. It corrected the false universal-coordinate premise, documented the intended product and phased architecture, preserved all binaries byte-for-byte, and stopped before application implementation.

## Current Repository State

The repository began at `1f650367a77a5e76f85d049f5b88b4d9a75f05c2` with all major sources at root, no package manifest, code, data, tests, build, or app scaffold. It now uses canonical `assets/`, `docs/`, `.agent/`, `artifacts/audit/`, and `tools/audit/` paths. Application build/tests are not applicable.

## Scope / Out of Scope

**Delivered:** Git/tree audit, binary metadata and hashes, master/PDF/sprite/reference inventory, Git-aware moves, corrected legend and links, project overview, alignment report, validation script, handoff.
**Excluded:** framework selection, viewer, geometry extraction, collision, pathfinding, doors at runtime, agents, animation, APIs, databases, or source-art editing.

## Source of Truth and confirmed facts

User-confirmed semantics precede the clean master, corrected legend/markups, door/interactions/animation specifications, approved structured data, and code. The master is a readable 8192 × 5460 PNG. All 9 PDFs are readable one-page sources with 4608 × 3072-point MediaBoxes; this is a page size, not an inherent pixel resolution. Yellow workstation dots mean priority, red means standard, and pose is independent. Door semantics remain red/green/blue/yellow/elevator as specified.

## Architecture recommendation and data model

For Phase 001, compare Canvas 2D, WebGL/PixiJS, and DOM/SVG and prefer a WebGL-oriented renderer plus accessible HTML UI if dependency and performance checks support it. For later navigation, a hybrid coarse grid/A* plus geometry refinement is more reversible than an unreviewed navmesh or visibility graph. Store validated JSON polygons/anchors in world coordinates, optionally deriving masks/spatial indexes. Use an event-driven central simulation store with explicit state machines and a generic metadata-driven sprite player. Code must not own authoritative geometry or access meanings.

Future records require stable IDs, world coordinates/bounds, source file/page/bounds, confidence, review flag, and notes. Door records additionally require connected zones, threshold, collider, access and visual state. Position records keep tier separate from pose.

## Milestones and acceptance

| Milestone | Status | Evidence / acceptance |
|---|---|---|
| Audit Git and sources | complete | Initial HEAD/tree recorded; every supplied binary inventoried |
| Organize canonical paths | complete | Git-aware moves; no obsolete root sources |
| Correct documentation | complete | Legend, overview, inventory and alignment report agree |
| Validate integrity/data | complete | 29/29 binary comparisons PASS; D01–D47 parse in order |
| Human review | pending | Manual-review register below |

## Test, visual-validation, and security strategy

`tools/audit/verify_repository.py` validates paths, PNG dimensions, PDF page counts/boxes, source hashes, and CSV IDs using only the standard library. `git diff --check` and text searches cover repository consistency. Visual landmark overlay validation is explicitly deferred because no PDF renderer was available; all markups remain review-required and blocked from geometry extraction. No secrets or local absolute runtime paths are required.

## Risks and rollback

| Risk | Impact | Mitigation |
|---|---|---|
| PDF page bounds differ from office content | Invalid geometry | Measure/rasterize and review distributed landmarks before extraction |
| Inferred door mapping is wrong | Invalid access/navigation | Retain CSV review flags |
| Sprite sheets are misclassified | Broken animation | Keep as unvalidated source; never guess metadata |
| 50 MB regular Git master repeatedly replaced | Repository growth | Preserve master; consider LFS only in a separate non-history-rewriting decision |

Rollback is `git revert` of the Task 000 commit; moves preserve unchanged blobs and the integrity artifact supplies old/final path mapping.

## Decision log

- **D-001 (2026-07-23):** selected the sole 8192 × 5460 clean candidate as the master and moved it unchanged to `assets/base/office-master.png`.
- **D-002:** retained PDFs as authoritative source documents under `assets/markups/pdf/`; their page dimensions do not establish final geometry.
- **D-003:** consolidated the `(1)` legend into the sole canonical `docs/AI_HUB_MARKUP_LEGEND.md` and corrected coordinate semantics.
- **D-004:** moved sprite candidates unchanged to `assets/sprites/source/` and examples to `assets/references/`; none was promoted to runtime-approved.
- **D-005:** moved the planning standard to `.agent/PLANS.md`; individual audits live under `.agent/plans/`.
- **D-006:** no authoritative roster exists; none was fabricated.
- **D-007:** SHA-256 plus byte equality against HEAD proves binary integrity. No Git LFS pointer is present; the master remains a regular Git object.

## Manual-review register

- **MR-001 — All markup alignment.** Source: nine PDFs and `docs/MARKUP_ALIGNMENT_REPORT.md`. Confidence: low. Distributed landmark/content-bound validation is unavailable. Wrong transforms corrupt all geometry. Render and approve each overlay. Blocks Phase 002 geometry, not Phase 001.
- **MR-002 — Door connections.** Source: `docs/DOOR_ACCESS.csv`; flagged doors: D02, D06, D07, D11, D12, D16, D17, D21, D25. Confidence: as recorded per row. Confirm against Rooms/Doors markups before door graph approval. Blocks final door graph, not Phase 001.
- **MR-003 — D45/D46 missing lights and D47 elevator.** Confirm fixture placement and elevator display against artwork. Blocks final access visuals, not Phase 001.
- **MR-004 — Positions and collisions.** Hand-drawn room/walk/object bounds and seated-versus-standing furniture inference remain unextracted. Blocks geometry/position approval.
- **MR-005 — Sprite metadata.** UUID identities, frame layout/order/timing and production suitability remain unresolved; source alpha was recorded. Blocks animation approval.
- **MR-006 — Agent roster.** No authoritative roster found. Blocks real-agent integration only.

## Progress log and validation

### 2026-07-23

- Read the canonical requirements and inspected the complete repository tree/history.
- Verified and organized 29 source binaries without byte changes.
- Corrected coordinate, workstation, door-light, and canonical-path documentation.
- Validated 47 ordered unique door IDs; 9 retain manual-review flags.
- Recorded the lack of an app scaffold and stopped before Phase 001.

## Remaining work and next approved task

After human review and merge, begin **Phase 001 — Static Office Viewer and Coordinate Foundation**: select a minimal renderer, load the unchanged master, fit/pan/zoom/reset, centralize and test world/screen conversion, show a debug cursor coordinate, test multiple viewports, measure performance, and provide visual evidence. No markup in production; no final geometry, pathfinding, agents, access runtime, or animation.

Preliminary acceptance: correct 8192 × 5460 image without distortion; tested round trips; responsive camera controls; keyboard-accessible primary controls; build/tests pass; visual artifact supplied.

## Final Report

Delivered canonical organization, corrected documentation, inventories, audit data, and repeatable validation. All binary integrity checks pass. Build and application tests are not applicable because no application exists. Manual review remains as MR-001–MR-006. Final status: **READY_FOR_REVIEW**.
