# Craft decisions

Implementation detail for corrections and new interfaces. Use the project's own system;
these are decision aids, not a design kit.

## Hierarchy and composition

- Identify the screen's task, primary information, secondary information and actions before
  styling anything.
- Communicate order with scale, contrast, position, alignment and spacing. Do not make all
  elements compete.
- Group related items more closely than unrelated items. Use indentation only for real nesting.
- Choose structure by content: prose for narrative, lists for comparable items, tables for
  cross-field comparison, panes for tools, cards for independent objects with boundaries.
- Align related labels, cells and controls on shared edges and baselines. Check optical
  alignment for icons and glyphs, not just bounding boxes.
- Respect intended density. A dense editor and an editorial article need different spacing.

## Typography

- Use the specified family. Improve role hierarchy (title, section, body, metadata), line
  length, line height, wrapping and contrast.
- Use tabular figures for comparable numbers and locale-aware formatting for dates/currency.
- Test long names, translations, large text and zoom. Avoid fixed heights on text containers.
- Do not add a second family for novelty; keep documented pairings and script fallbacks.

## Color and surfaces

- Work with semantic roles: text, muted text, surface, border, action, selection, status.
- Verify contrast on the actual rendered composite, including overlays, gradients, dark theme
  and interaction states.
- Use elevation and borders only where they communicate layering or grouping.
- Keep requested gradients, neon accents and glass treatments; improve their legibility and
  cost rather than replacing them.

## Controls and feedback

- Use native or library components with correct roles, names and state semantics.
- Make action priority match task priority. Provide a clear primary action and quieter secondary ones.
- Preserve keyboard shortcuts, selection, scroll position, form values and undo behavior.
- Implement default, hover, focus, pressed, disabled, loading, success, error and empty states
  where applicable. Bind feedback to real outcomes.
- Use honest empty/error/offline states with a next action; never invent placeholder data.

## Content

- Prefer concise, accurate, product-specific language over slogans.
- Errors say what happened and what to do, preserve input, and use plain language.
- Remove redundant label/helper/tooltip text only when the information is genuinely duplicated.
- Do not remove meaningful metadata, status or instructions in the name of minimalism.

## Motion and performance

- Motion should explain a change of state, continuity or orientation. Prefer short, stable
  transitions for frequent actions.
- Respect reduced-motion settings; avoid perpetual decorative movement and layout shifts.
- Avoid new heavy dependencies or effects without measurement. Preserve stable image dimensions
  and avoid unnecessary repaint work on low-power devices.
- If performance was not measured, say so rather than claiming improvement.
