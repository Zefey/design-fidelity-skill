# Visual QA

Use this guide after the first browser render and during every comparison pass.

## Capture Conditions

- Match reference width and height exactly.
- Match browser zoom and device scale when known.
- Wait for fonts, images, and stable data.
- Disable transitions, animations, carets, timestamps, and random content.
- Capture the same scroll position and element bounds.
- Use PNG to avoid compression artifacts.

## Comparison Order

1. **Frame**: viewport, page background, content bounds, fixed elements, and overflow.
2. **Major geometry**: section heights, columns, tracks, panels, navigation, and large gaps.
3. **Typography**: loaded font, weight, size, line height, width, wrapping, and baseline.
4. **Components**: repeated dimensions, padding, gaps, controls, borders, radii, and states.
5. **Assets and effects**: image source/crop, icon variant, color, opacity, shadow, and blur.

## Diagnose Diff Patterns

| Diff pattern | Likely cause |
| --- | --- |
| Everything shifted equally | Outer padding, header height, scroll position, or viewport |
| Text and following content drift | Font, line height, width, or wrapping |
| Repeated outlines around every item | Shared gap, padding, border, or component size |
| Images differ while boxes align | Asset, crop, focal point, or loading state |
| Thin halos around aligned text | Font rasterization or device-scale difference |
| Bottom diverges more than top | Accumulated spacing or line-height error |
| Only dynamic regions differ | Data, animation, clock, carousel, or loading state |

## Interpret Metrics

The comparison script reports changed-pixel ratio, mean absolute RGB error, and RMS RGB error. Use ratios to locate broad changes and mean error to track convergence, but inspect the diff image before accepting an improvement. Do not enforce one threshold across browsers and operating systems. Ignore antialiasing halos only after geometry and typography measurements are correct.

## Final Inspection

- Compare desktop and mobile independently.
- Test the longest realistic copy.
- Open dropdowns, dialogs, tabs, and validation states represented in the design.
- Check hover, focus, disabled, loading, empty, and error states when supplied.
- Confirm no implementation-only helper text or chrome remains.
