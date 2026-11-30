# Platform guidelines

Use the conventions of the host platform first. This table is a context check, not a mandate
to adopt new technologies. Never assume one platform's rules apply to another.

| Context | Preserve and prioritize | Common false positive | Authority |
|---|---|---|---|
| Marketing / editorial web | Brand expression, credible evidence, clear next action, reading order | Large expressive headline, asymmetry, gradients | NN/g visual hierarchy |
| Web app / SaaS | Task hierarchy, efficient navigation, density, forms, tables, states | Standard sidebar, library controls, Inter when requested | WCAG 2.2, NN/g forms |
| iOS / iPadOS | Native navigation, safe areas, Dynamic Type, VoiceOver, system materials, menus | Rounded system controls, native blur, tab bars | Apple HIG |
| Android | Material/native components, adaptive window classes, insets, back, TalkBack, font scale | Material color roles, FAB, conventional cards | Android/Material 3 guidance |
| macOS / Windows / Linux desktop | Menus, toolbars, resizing, shortcuts, focus, selection, dense panes, OS integration | Compact toolbars, split panes, system fonts | Apple HIG, Fluent 2, platform toolkits |
| Electron / Tauri | Desktop conventions plus web accessibility; real window controls and focus | Desktop chrome and menus | Platform docs + WCAG |
| Flutter / React Native | Chosen toolkit, platform interactions, safe areas, gestures, text scaling | Platform-specific controls over uniform styling | HIG, Android guidance |
| Dashboards / developer tools | Information density, tables, charts, command interfaces, filters, status, keyboard workflows | Dense panes, monospace data, compact rows | NN/g dashboards, WCAG |
| Games / entertainment | HUD legibility, input mapping, controller focus, safe zones, genre identity | Neon, ornament, unconventional type or motion | Usability principles + platform input guidance |
| Editorial / e-commerce | Content hierarchy, product presentation, trust, reading experience, brand expression | Editorial serif, promotional badges, poster grids | NN/g microcopy/deceptive patterns |
| Browser extensions | Small popup, fast task, accurate status, minimal permissions | Dense rows, restrained identity | Host browser guidance |

## Cross-cutting rules

- Touch: inspect hit areas, insets, gestures and gesture alternatives.
- Pointer/keyboard: inspect hover, focus, context menus, shortcuts and focus restoration.
- Resizable windows and foldables: test supported sizes, not only phone and desktop.
- Native apps: keep system semantics and assistive-technology integration.
- If platform-specific tests are unavailable, document the limitation rather than assuming parity.

## Source starting points

- Apple Human Interface Guidelines: https://developer.apple.com/design/human-interface-guidelines/
- Android adaptive layouts: https://developer.android.com/develop/ui/compose/layouts/adaptive
- Material 3 theming: https://developer.android.com/jetpack/compose/designsystems/material3
- Fluent 2: https://fluent2.microsoft.design/
- WCAG 2.2: https://www.w3.org/TR/WCAG22/
