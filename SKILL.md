---
name: design-fidelity-skill
description: Recreate Figma frames, UI screenshots, prototypes, or existing web pages in production frontend code with measured visual parity. Use when implementing or correcting a design-driven page/component, when the user asks for pixel-perfect or high-fidelity reproduction, or when visual comparison and iterative browser screenshots are required.
---

# Design Fidelity

Reproduce the supplied design instead of inventing a nearby interpretation. Preserve the repository's framework, component library, conventions, and behavior while closing visual differences through measured browser feedback.

## Non-negotiable Rules

- Treat the design reference as the visual source of truth and the repository as the implementation source of truth.
- Do not redesign, embellish, simplify, or substitute generic AI styling unless requested.
- Reuse existing components and tokens when they can match the reference. Do not introduce a new UI framework solely for fidelity.
- Use original images, icons, fonts, and copy whenever available. Do not approximate inspectable assets with CSS or emoji.
- Validate at the exact target viewport. Never claim visual parity from code inspection alone.
- Keep functionality complete. A static visual match is insufficient when controls or states are visible.

## Select the Input Path

1. **Figma frame or node**: Prefer a Figma MCP or connector. Read frame dimensions, auto-layout, constraints, styles, variables, component properties, and exportable assets.
2. **Screenshot or image**: Inspect the original-resolution image. Record its exact pixel dimensions and distinguish observed facts from responsive behavior that must be inferred.
3. **Existing URL or prototype**: Use browser inspection to measure computed styles, responsive behavior, interactions, and assets. Reproduce only the authorized scope.
4. **Multiple references**: Map each reference to a viewport and state before coding. Do not mix measurements from different breakpoints.

If a required reference is unavailable, ask for it only when the missing information materially blocks a faithful result. Otherwise proceed with the smallest explicit assumption and report it.

## Workflow

### 1. Establish the Target Matrix

Before editing, record the route/component, reference for each state, viewport dimensions, device pixel ratio when relevant, represented breakpoints, and required interaction states. Use reference dimensions when no viewport is supplied. Never scale a desktop screenshot to evaluate mobile.

### 2. Inspect the Repository

Read the nearest implementation, styles, shared components, design tokens, routing, and asset conventions. Check dependencies before adding any. Preserve architecture and data flow; scope edits to the requested surface.

### 3. Extract Design Facts

Build a compact checklist covering:

- page and section geometry;
- grid/flex tracks, alignment, gaps, padding, and overflow;
- typography family, weight, size, line height, and wrapping;
- exact colors, borders, radii, shadows, and opacity;
- asset dimensions, crop mode, and focal point;
- repeated component dimensions and state differences;
- responsive changes between supplied references.

Measure rather than guess whenever the source or browser exposes a value.

### 4. Implement from Structure to Detail

Work in this order: page geometry, repeated component sizing, typography, assets, visual effects, then interactions and responsive states. Avoid tuning small details while major geometry is wrong.

### 5. Render at the Same Viewport

Start the repository's normal development server. Use browser or Playwright tooling to set the exact viewport, wait for network activity and `document.fonts.ready`, disable unstable animations/carets, set deterministic data, and capture the full target or precisely bounded component. Do not resize screenshots after capture.

### 6. Compare and Iterate

Read [references/visual-qa.md](references/visual-qa.md) before the first comparison.

When both screenshots are local files, run:

```powershell
python scripts/compare_images.py reference.png actual.png --output diff.png --json metrics.json
```

Use the script path relative to this skill directory. If Pillow is unavailable, use browser overlays or available image inspection instead of installing packages without approval.

Fix differences in this order: viewport/outer bounds, section geometry, typography/wrapping, component spacing, assets/colors, then decoration. Capture again after each meaningful correction batch. Continue until no material differences remain or a source limitation is documented.

### 7. Verify Behavior and Responsive Layout

Check all supplied viewports and visible states. Verify no horizontal overflow, clipping, overlap, font/image layout shift, unstable control sizing, incorrect image crop, or broken keyboard/pointer interaction. Run task-scoped tests and lint/build checks; separate unrelated project-wide failures from touched-file regressions.

## Completion Gate

Do not report completion until:

- the implementation was rendered in a real browser;
- every supplied breakpoint received a same-viewport comparison;
- material differences were corrected or explicitly blocked;
- visible interactions were exercised;
- the final response names checked viewports and remaining assumptions.

Pixel metrics are evidence, not the sole definition of quality. Small antialiasing differences can be acceptable; shifted geometry, wrong wrapping, missing assets, or inconsistent states are not.
