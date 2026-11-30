# Layout and composition

Rules: `catalog/layout-and-composition.json` (WD-L001–WD-L021). Composition follows information
architecture, tasks, content density and platform conventions — not a preferred grid.

## Ask first

- What is the primary task and what information must be visible together?
- Do the chosen columns, cards and whitespace express real relationships?
- Does the layout work at supported sizes, with long content and at large text?

## Common findings

- **Template composition** (WD-L001–L007): everything centered, repeated hero recipe,
  three equal feature cards, bento grids, arbitrary asymmetry. Change only when the template
  hides real content differences.
- **Excess surfaces** (WD-L008–L011): nested cards, bordered sections, rounded outer frame,
  excessive padding. Flatten redundant containers; use headings, rows and spacing.
- **Broken grouping** (WD-L012–L017): artificial balance, oversized navigation chrome,
  unnecessary sidebar, inconsistent edges, floating elements, fixed-height voids and clipping.
- **Platform mismatch** (WD-L018/L019): desktop as a stretched mobile column or mobile as a
  stack of desktop panes.
- **Priority failure** (WD-L021): dashboard decoration outweighs real data and actions.

## Repair strategy

1. Define reading order and task priority.
2. Align on meaningful edges; group by relationship.
3. Choose structure from content: list, table, pane, prose or card.
4. Remove redundant containers and decorations.
5. Test responsive ranges and long/localized content before finalizing spacing.

## Acceptable contexts

Centered heroes on marketing pages, deliberate asymmetry in editorial design, a sidebar in a
complex tool, a bento grid with genuinely unequal metrics, and card grids for parallel objects
are all valid when they serve the content. Do not remove them merely because they are common.
