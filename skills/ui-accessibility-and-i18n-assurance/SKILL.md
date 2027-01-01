---
name: ui-accessibility-and-i18n-assurance
description: >-
  Verifies graphical interfaces in the running app: responsive layout, loading/empty/error states,
  accessibility (semantics, keyboard, focus, contrast, labels), and localization including RTL and
  locale formatting. Use only when the project has a user interface and a change affects components,
  styles, routes, forms, text, or layout; or when asked to review UI, accessibility, localization,
  or visual regressions.
license: MIT
metadata:
  author: "Zeidex (zeiad6)"
  version: "1.0.0"
  category: ui-a11y-i18n
---

# UI, Accessibility, and i18n Assurance

## Purpose

Prevent F-UI-01..04: broken layout/responsiveness, missing loading/empty/error states, accessibility
barriers, and broken localization/RTL/formatting. Automated checks support but never replace manual
inspection of the changed flow.

## Scope

Covers responsive layout, UI state coverage, accessibility, and localization/RTL for projects with a graphical interface and UI changes.

## Activation conditions

- Project includes a browser/mobile/desktop graphical interface and the change touches UI.
- A new component/page/form/modal/navigation entry is added or modified.
- The requirement mentions accessibility, RTL, languages, responsive behavior, or design system.
- Do not run for pure backend/CLI/library tasks with no user interface.

## Required evidence

- Screenshots or measured layout at representative viewports (mobile 375px, tablet 768px, desktop
  ≥1280px, plus zoom 200%) for changed screens, or objective DOM/layout measurements where
  screenshots are impossible.
- State matrix observation: initial/loading, empty, error (failed request), success, submitting
  (disabled/double-submit guard), unauthorized if applicable.
- Automated a11y tool output (axe/Lighthouse/Playwright accessibility API if available) **and** a
  manual keyboard-only pass (Tab/Shift+Tab/Enter/Space/Escape) and semantics check for the changed
  flow.
- Locale check: each supported locale/direction (including RTL if supported) rendered; translation
  key completeness comparison; CSS logical-property check; date/number/currency via locale APIs.
- Console/network errors during the flow (none unexpected).

## Procedure

1. **Run the app and exercise the changed flow.** If it cannot run (missing backend/config), record
   `blocked` and fall back to static inspection explicitly labelled as not runtime-verified.
2. **Responsive/layout.** Inspect at mobile/tablet/desktop and 200% zoom: no horizontal overflow,
   clipped/overlapping text, hidden primary action, broken sticky/fixed elements. Compare against
   intended design; capture before/after screenshots for visual changes. (F-UI-01)
3. **State coverage.** Trigger slow response, empty list, API error, invalid submit, and success.
   Check each has visible, usable UI: loading indicator/disabled submit, empty explanation,
   actionable error/retry, success feedback. (F-UI-02)
4. **Accessibility.**
   - Semantics: buttons are `<button>`, links `<a>`, form fields have `<label>`/accessible name,
     images have appropriate `alt`, headings hierarchical, landmarks/regions present.
   - Keyboard: every interactive element reachable and operable; visible focus indicator; focus
     order logical; modals trap/restore focus; Escape closes as expected; no keyboard trap.
   - Contrast and content: text contrast ≥ 4.5:1 (large text 3:1), non-text UI ≥ 3:1; errors are
     announced (`aria-live`/`role="alert"`) and tied to fields; video/animation respects
     reduced-motion.
   - Run axe/Lighthouse if available; treat automated results as leads, confirm manually; do not
     flag purely decorative empty-alt images. (F-UI-03)
5. **Localization/RTL.** Verify no hardcoded user-visible strings; translation key sets complete;
   use logical CSS properties (`margin-inline-start`, `inset-inline`) instead of left/right for
   mirrored layouts; icons/directional arrows mirror correctly; dates/numbers/currency formatted with
   `Intl`/CLDR APIs for each locale; test pseudo-localized longer text for truncation. Render RTL
   and inspect. (F-UI-04)
6. **Repair minimally.** Use the project's existing component/design-system primitives; add
   semantic elements, labels, focus styles, state branches, logical properties, locale keys; do not
   redesign unrelated UI or add a UI framework.
7. **Regression check.** Compare changed screens before/after; run existing component/e2e tests;
   ensure no console errors.

## Detection signals

- Horizontal scroll/clipping/overlap at narrow width; element disappears; visual diff unexpected
  (F-UI-01).
- Missing loading/disabled/empty/error/retry states; form double-submit possible (F-UI-02).
- `div`/`span` with click handlers, no label/alt, removed outline, non-semantic controls, low
  contrast, error not announced (F-UI-03).
- Hardcoded strings, physical left/right CSS in mirrored layout, missing translation keys, manual
  date format strings (F-UI-04).

## Severity

- **High:** primary flow unusable by keyboard/screen reader; content clipped/unreachable on common
  viewport; form can double-submit; error state crashes or loses user input; RTL layout unusable.
- **Medium:** missing empty/loading feedback on secondary view; partial translation gaps; contrast
  issue on secondary text; focus order awkward but operable.
- **Low:** minor spacing/label polish with no usability impact.

## Repair

Use the project's existing component and design-system primitives: add semantic elements, labels,
focus styles, missing loading/empty/error branches, logical CSS properties, and translation keys.
Keep visual changes limited to the affected screen; do not redesign unrelated UI or add a UI
framework without approval.

## Verification

Observed layout at representative viewports and states, manual keyboard pass plus automated a11y
result (or `blocked` if unavailable), rendered locale/RTL check, translation-key completeness, and
existing component/e2e tests passing without new console errors.

## Regression prevention

Keep before/after screenshots or measurements for changed screens; add component/e2e tests for states, keyboard flow, and i18n keys where the project already has testing; record manual keyboard/screen-reader checks.

## False-positive controls

- Automated tools produce false positives and miss real issues; verify each finding manually.
- Decorative images with empty `alt` are correct; not every image needs description.
- Single-locale apps may not need i18n unless the requirement says so; brand names may stay
  untranslated.
- Headless rendering font differences and intentional redesigns are not defects; compare against an
  explicit baseline/design.
- Server-rendered pages may manage states via navigation; inspect the actual flow.

## Escalation / human approval

Ask before adding dependencies (test/a11y libraries, i18n framework), changing the design system,
or modifying shared layout that affects unrelated screens. Do not upload screenshots of
authenticated/private data outside the workspace; keep evidence local and redacted.

## Final report

Viewports/states/locales actually observed, screenshots or measurements (locations), automated +
manual a11y results, i18n key/RTL check results, and `blocked` checks (e.g., app not runnable).

## References

- Failure IDs: F-UI-01..04.
- Source keys: `owasp_asvs`, `engineering_control`; UI/a11y review pattern noted in
  `research/EXISTING_SKILLS_COMPARISON.md`.
