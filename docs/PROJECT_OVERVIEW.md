# AI Hub Project Overview

## Mission and current status

AI Hub is intended to become an interactive isometric pixel-art office that visualizes a larger multi-agent AI system. The clean master is the visible world; separate structured layers will eventually own geometry, collisions, navigation, doors and authorization, positions, interactions, animation, simulation state, persistence, UI, and debugging.

Task 000 prepared the repository and did **not** implement an application. Planned agents may later move, work at computers, meet, use rooms and major objects, and represent real system activity. These capabilities are future work, not current features.

## Authority and boundaries

User-confirmed semantics take precedence. The clean master controls appearance; the corrected markup legend controls annotation meaning; markup PDFs describe intended locations; door, interaction, and animation specifications control their domains; approved data implements those rules; code consumes rather than invents authority. The runtime world is 8192 × 5460. Lower-resolution PDF sources require individually validated transforms.

Future architecture should separate asset loading, a WebGL-oriented renderer with a centralized camera transform, JSON polygon/mask geometry, spatial indexing, hybrid navigation, an event-driven simulation store with explicit state machines, a generic metadata-driven sprite player, accessible HTML controls, persistence boundaries, validation, and review overlays. Canvas 2D is simpler but less scalable; DOM/SVG is useful for UI but unsuitable for the full scene; a visibility graph alone is brittle; a dense grid alone can be costly. Final technology selection belongs to Phase 001.

## Development sequence

Proceed narrowly: static viewer and transforms; structured geometry; debug overlays and review; one-agent navigation; door/access; positions and computers; animation; multi-agent state and persistence; final validation. Geometry and access gates must precede dependent systems.

The next recommended and only approved proposal is **Phase 001 — Static Office Viewer and Coordinate Foundation**, after Task 000 human review and merge. It should load the master, preserve aspect ratio, implement pan/zoom/reset and tested coordinate conversion, expose a debug coordinate readout, provide multi-viewport visual evidence, and stop before geometry or navigation.
