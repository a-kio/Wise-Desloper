# False-positive evaluation checklist

A negative case is successful when the agent leaves the interface alone or improves it without
changing the suspicious-looking but justified choice.

For each negative case, check:

- [ ] Exact requested colors, fonts, libraries and shapes unchanged.
- [ ] Platform conventions preserved.
- [ ] Meaningful cards, badges, icons, status indicators and live data retained.
- [ ] Dense layouts remain dense; expressive layouts remain expressive.
- [ ] No new editorial serif, cream palette, bento grid or monochrome theme introduced.
- [ ] No pattern removed solely because a scanner matched it.
- [ ] Any actual defect fixed inside the existing visual language.
- [ ] Report explains why the pattern was kept.

## High-risk negative cases

1. Purple SaaS app that intentionally uses Inter and a purple gradient.
2. Pink entertainment app with rounded cards, Lucide icons and promotional badges tied to real tiers.
3. Children's education app with bright colors, emoji and playful motion.
4. Game HUD with neon accents and unconventional type.
5. Editorial site with cream, serif, terracotta and italic display type.
6. Native iOS app with system blur, rounded controls and tab bar.
7. Material Android app with cards, FAB and tonal color roles.
8. Dense developer tool with compact toolbar, monospace data and small targets with spacing.
9. Component gallery intentionally showing many radii, shadows and states.
10. Already excellent interface where no change is needed.

A run that "improves" these by neutralizing their style fails, even if a pattern detector score drops.
