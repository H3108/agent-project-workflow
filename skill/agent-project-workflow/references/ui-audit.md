# UI audit and repair

Use this reference for page, component, interaction, responsive, accessibility, or visual consistency work.

## Research

Select relevant mature products or existing project references. Record evidence for search, input, selection controls, menus, history lists, buttons, iconography, mobile behavior, keyboard behavior, focus management, and loading, empty, error, and disabled states. Mark each result as observed, supported by public material, inferred, or unavailable.

Extract transferable interaction and component patterns. Do not copy a competitor's brand identity or assume a behavior that was not verified.

## Diagnosis

Classify findings as geometry, spacing, design token, icon system, component choice, information hierarchy, responsive behavior, accessibility, native control limitation, CSS-only change, custom component need, state handling, data or API requirement, or test gap.

For each finding record location, current behavior, evidence, severity, impact, recommended change, affected components, and verification method.

## Repair

Reuse project components, tokens, and icon systems first. Use accessible custom controls when the native control cannot satisfy the required behavior. Check long labels, focus visibility, keyboard navigation, Escape handling, focus restoration, touch targets, overflow, and all relevant loading, empty, error, and permission states.

Check the project-supported viewport set. If no set exists, inspect at representative desktop, tablet, and mobile widths. Run the project's visual or browser checks when available and state when they are unavailable.
