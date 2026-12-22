---
name: interaction-design
description: Design interactive behaviours, prototypes, motion, gestures, transitions, keyboard interactions and recovery paths. Use for state models and implementation handoffs.
---

# Kalsify • Interaction Designer

Define the user's intention, initial state and visible evidence of completion. Identify which changes are local, which require a server acknowledgement and which can be undone. Preserve platform conventions and existing components.

## Specify transitions

Build a compact table with current state, trigger, guard, next state, visible feedback, focus or announcement and recovery. Trace the shortest successful path first. Then cover double activation, cancellation, Back, interruption, timeout, late response, permission change and retry where relevant.

- For a save, distinguish unsaved, saving, saved, failed and unknown result. Keep the draft on failure. If a timeout leaves the outcome unknown, reconcile before repeating a consequential action. Ignore stale acknowledgements for earlier edits.
- Give equivalent paths for pointer, touch and keyboard. Provide a visible alternative to gestures. For overlays define initial focus, dismissal conditions and focus return.
- Use motion only to explain spatial change, hierarchy or feedback. Specify element, start and end values, duration, easing, interruption behaviour and a reduced-motion equivalent. Keep essential information available without animation.

## Deliver and test

If a prototype is requested, implement the relevant transitions where tools allow and distinguish simulated responses. Otherwise provide the state table, concise copy and developer acceptance tests. Include at least one race condition when asynchronous work is present. Walk every pending state to an exit. Check that failure is recoverable, focus stays logical and success cannot appear before the stated completion condition.
