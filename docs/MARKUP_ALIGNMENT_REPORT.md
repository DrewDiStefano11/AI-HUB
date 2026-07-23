# Markup Alignment Report

## Method and limitation

Task 000 verified each source PDF is readable, one page, and has a 4608 × 3072-point MediaBox. This is a PDF page measurement, **not a native raster resolution**. The master is 8192 × 5460 (aspect ratio about 1.500366); each PDF page is 1.5. The small ratio difference means whole-page independent X/Y scaling must not be approved without visual calibration. This environment lacked a PDF renderer, so office-content bounds and distributed landmark overlays could not be measured. No source is approved for geometry extraction.

A future inspection must render every page at a documented resolution, measure the office rectangle, and compare outer corners, Central Nexus, elevator, both stairs, hallway intersections, robot tubes, distinctive rooms, and furniture clusters.

## Registry

| Source | Purpose | Pages | Page size (points) | Inspection raster | Content rectangle | Preliminary whole-page scale (X, Y) | Status | Confidence |
|---|---|---:|---:|---|---|---|---|---|
| `assets/markups/pdf/Chairs-Standing desks.pdf` | position tiers/anchors | 1 | 4608 × 3072 | UNRESOLVED | UNRESOLVED | 1.777778, 1.777344 | REQUIRES_MANUAL_REVIEW | low |
| `assets/markups/pdf/Computers.pdf` | computer anchors | 1 | 4608 × 3072 | UNRESOLVED | UNRESOLVED | 1.777778, 1.777344 | REQUIRES_MANUAL_REVIEW | low |
| `assets/markups/pdf/Door Lights.pdf` | access lights | 1 | 4608 × 3072 | UNRESOLVED | UNRESOLVED | 1.777778, 1.777344 | REQUIRES_MANUAL_REVIEW | low |
| `assets/markups/pdf/Doors.pdf` | door IDs/bounds | 1 | 4608 × 3072 | UNRESOLVED | UNRESOLVED | 1.777778, 1.777344 | REQUIRES_MANUAL_REVIEW | low |
| `assets/markups/pdf/Interactive Objects.pdf` | major interactions | 1 | 4608 × 3072 | UNRESOLVED | UNRESOLVED | 1.777778, 1.777344 | REQUIRES_MANUAL_REVIEW | low |
| `assets/markups/pdf/Objects.pdf` | object collision intent | 1 | 4608 × 3072 | UNRESOLVED | UNRESOLVED | 1.777778, 1.777344 | REQUIRES_MANUAL_REVIEW | low |
| `assets/markups/pdf/Rooms.pdf` | room identities/bounds | 1 | 4608 × 3072 | UNRESOLVED | UNRESOLVED | 1.777778, 1.777344 | REQUIRES_MANUAL_REVIEW | low |
| `assets/markups/pdf/Walk paths.pdf` | walkable intent | 1 | 4608 × 3072 | UNRESOLVED | UNRESOLVED | 1.777778, 1.777344 | REQUIRES_MANUAL_REVIEW | low |
| `assets/markups/pdf/Walls.pdf` | wall collision intent | 1 | 4608 × 3072 | UNRESOLVED | UNRESOLVED | 1.777778, 1.777344 | REQUIRES_MANUAL_REVIEW | low |

## Transform decision

The page rectangle may be used only after confirming it equals the visible office rectangle. If confirmed, the preliminary mapping is `worldX = markupX × 1.777777…` and `worldY = markupY × 1.77734375`; because the factors differ, this would indicate a slight export/page aspect discrepancy and requires approval rather than silent stretching. If margins exist, measured content bounds replace the page bounds. Rotation, crop, and distortion are UNRESOLVED.
