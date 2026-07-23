# Repository Inventory

Task 000 classification of every supplied source asset. Detailed hashes are in [`artifacts/audit/asset-integrity.json`](../artifacts/audit/asset-integrity.json).

## Canonical documents

| Path | Classification | Purpose |
|---|---|---|
| `AGENTS.md` | AUTHORITATIVE | Repository rules |
| `.agent/PLANS.md` | AUTHORITATIVE | Planning standard |
| `.agent/plans/000-repository-audit.md` | GENERATED AUDIT ARTIFACT | Task 000 record and handoff |
| `docs/AI_HUB_MARKUP_LEGEND.md` | AUTHORITATIVE | Markup semantics and transforms |
| `docs/DOOR_ACCESS.csv` | AUTHORITATIVE, REVIEW FLAGS APPLY | D01–D47 access intent |
| `docs/INTERACTIONS.md` | AUTHORITATIVE | Future interaction contract |
| `docs/ANIMATION_MANIFEST.md` | AUTHORITATIVE CONTRACT, ASSETS UNVALIDATED | Animation requirements |

## Master and markup sources

| Path | Classification | Metadata |
|---|---|---|
| `assets/base/office-master.png` | AUTHORITATIVE | 8192 × 5460; 50161177 bytes; integrity PASS |
| `assets/markups/pdf/Chairs-Standing desks.pdf` | SOURCE | 1 page; 4608 × 3072 PDF points; integrity PASS |
| `assets/markups/pdf/Computers.pdf` | SOURCE | 1 page; 4608 × 3072 PDF points; integrity PASS |
| `assets/markups/pdf/Door Lights.pdf` | SOURCE | 1 page; 4608 × 3072 PDF points; integrity PASS |
| `assets/markups/pdf/Doors.pdf` | SOURCE | 1 page; 4608 × 3072 PDF points; integrity PASS |
| `assets/markups/pdf/Interactive Objects.pdf` | SOURCE | 1 page; 4608 × 3072 PDF points; integrity PASS |
| `assets/markups/pdf/Objects.pdf` | SOURCE | 1 page; 4608 × 3072 PDF points; integrity PASS |
| `assets/markups/pdf/Rooms.pdf` | SOURCE | 1 page; 4608 × 3072 PDF points; integrity PASS |
| `assets/markups/pdf/Walk paths.pdf` | SOURCE | 1 page; 4608 × 3072 PDF points; integrity PASS |
| `assets/markups/pdf/Walls.pdf` | SOURCE | 1 page; 4608 × 3072 PDF points; integrity PASS |

## Sprite sources

All files are SOURCE/CANDIDATE and unapproved; UUID names do not establish identity. Frame order and animation metadata remain unresolved.

| Path | Dimensions | Alpha |
|---|---:|---:|
| `assets/sprites/source/791eeb5a-09f5-4c81-b691-271f59b258d0.png` | 1086 × 1448 | True |
| `assets/sprites/source/Nexus Tube Sprite.png` | 1254 × 1254 | True |
| `assets/sprites/source/d85660f4-dd62-4dbc-baa6-7ccd75361bf0 (1).png` | 1086 × 1448 | True |
| `assets/sprites/source/d85660f4-dd62-4dbc-baa6-7ccd75361bf0 (10).png` | 1086 × 1448 | True |
| `assets/sprites/source/d85660f4-dd62-4dbc-baa6-7ccd75361bf0 (11).png` | 1086 × 1448 | True |
| `assets/sprites/source/d85660f4-dd62-4dbc-baa6-7ccd75361bf0 (12).png` | 1086 × 1448 | True |
| `assets/sprites/source/d85660f4-dd62-4dbc-baa6-7ccd75361bf0 (13).png` | 1086 × 1448 | True |
| `assets/sprites/source/d85660f4-dd62-4dbc-baa6-7ccd75361bf0 (14).png` | 1086 × 1448 | True |
| `assets/sprites/source/d85660f4-dd62-4dbc-baa6-7ccd75361bf0 (2).png` | 1086 × 1448 | True |
| `assets/sprites/source/d85660f4-dd62-4dbc-baa6-7ccd75361bf0 (3).png` | 1086 × 1448 | True |
| `assets/sprites/source/d85660f4-dd62-4dbc-baa6-7ccd75361bf0 (4).png` | 1086 × 1448 | True |
| `assets/sprites/source/d85660f4-dd62-4dbc-baa6-7ccd75361bf0 (5).png` | 1086 × 1448 | True |
| `assets/sprites/source/d85660f4-dd62-4dbc-baa6-7ccd75361bf0 (6).png` | 1086 × 1448 | True |
| `assets/sprites/source/d85660f4-dd62-4dbc-baa6-7ccd75361bf0 (7).png` | 1086 × 1448 | True |
| `assets/sprites/source/d85660f4-dd62-4dbc-baa6-7ccd75361bf0 (8).png` | 1086 × 1448 | True |
| `assets/sprites/source/d85660f4-dd62-4dbc-baa6-7ccd75361bf0 (9).png` | 1086 × 1448 | True |
| `assets/sprites/source/d85660f4-dd62-4dbc-baa6-7ccd75361bf0.png` | 1086 × 1448 | True |

## Reference assets

These must not be loaded as the master, runtime geometry, roster, or approved sprite sheets.

| Path | Classification | Dimensions |
|---|---|---:|
| `assets/references/Example of populated floor plan.png` | REFERENCE | 1536 × 1024 |
| `assets/references/Sprite Jobs.png` | REFERENCE | 1536 × 1024 |

## Missing and unresolved dependencies

No application manifest, source code, tests, structured runtime data, markup PNG exports, or authoritative agent roster exists. No duplicate active documents or binary assets remain. The markup transforms, door rows flagged for review, workstation poses, sprite identities/frame layouts, and visual classification require future human review.
