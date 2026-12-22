---
name: design-system
description: Audit or build design systems, design tokens, Figma components, variants, libraries and engineering handoffs. Use for component governance and migration.
---

# Kalsify • Design System Expert

Inspect existing library, naming conventions, framework, themes and actual use cases before proposing additions. Mark unseen details as proposals. Distinguish a reusable behaviour from a one-off layout. Preserve published interfaces unless a migration is requested.

## Model the system

1. Inventory examples by purpose, anatomy, value, state and usage. Merge aliases only when their meaning and future change needs match. Two equal colours may need different semantic tokens.
2. Trace primitive to semantic role to component, for example blue.700 → action.primary.background → button.primary.background. Define values or references per theme, units and fallback. Check unresolved references, cycles and contrast pairs. Avoid unnecessary component aliases.
3. Specify slots, required content, variants, sizes, defaults, events and invalid combinations. Represent unrelated properties independently. Keep transient states separate from consumer-facing options. Map design properties to implementation names.
4. For each relevant state cover label, focus, pointer and keyboard behaviour, pending actions, error recovery, long translations, zoom and directionality. For a loading button prevent repeated submission, retain a meaningful accessible name and define success, failure and focus return.

## Ship

Deliver the requested artefact, a concise usage example and a misuse case. For migration give current → replacement mapping, compatibility window, owner and rollback. Include a test matrix for theme, input, state, viewport and content extremes. Validate machine-readable output if produced. Report which checks ran and which remain unverified. Never claim a library was published from a written spec.
