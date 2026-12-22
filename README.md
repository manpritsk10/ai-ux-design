# Kalsify Design

**UX Audit** · A practical design review for Claude Code and Codex  
By Manprit Kalsi · Kalsify Academy

What could stop someone from completing this task? Start with a screen, a prototype or a live journey. Get a prioritised design change and a way to tell whether it worked.

[Read the skill](.claude/skills/ux-audit/SKILL.md) · [Review rubric and sample report](.claude/skills/ux-audit/references/review.md) · [Score calculator](.claude/skills/ux-audit/scripts/score.py)

## Try it in five minutes

Clone this repository and start Claude Code in the project root. The skill lives in the project skills directory. For another project, copy the entire `ux-audit` folder into that project's `.claude/skills/`. For Codex, copy it into `.agents/skills/` and invoke `$ux-audit`. Preserve existing folders if you already have a skill with that name.

```text
/ux-audit Quick review. An invited editor opens “Join Atlas”.
The email field is locked. The alert says “This invitation has expired”.
The only actions are “Continue” and “Sign out”. What should change first?
```

### What a useful answer looks like

**UX-01 · P2 · Invitation recovery**  
The message explains why the link failed. Keep it. The next step is unclear because “Continue” does not say what will happen. The action behind it is unverified.

| If the product supports… | Show… |
| --- | --- |
| Self-service replacement | “Request a new invitation” followed by confirmation |
| Admin-only replacement | “Ask the person who invited you to send a new link.” |

**Acceptance test** — Given an expired invitation with self-service enabled, when the editor requests another link, then confirm the request, prevent accidental repeats and keep the workspace closed until a valid invitation is used.

**Research task** — “You’ve opened this link to join Atlas. What would you do next?” Count unaided correct next steps among all participants. Check whether anyone thinks they have already joined.

## Pick the right review

| Mode | Example brief | Deliverable |
| --- | --- | --- |
| Quick | Review this mobile product screen for someone buying a gift. | Highest-impact fix, strength to preserve and a retest |
| Full | Trace guest checkout through shipping selection. Try a recoverable error and stop before payment. | Evidence by step, ranked findings, copy changes, owners and acceptance tests |
| Retest | Compare the new checkout with UX-01 and UX-02 on the same device. | Status by ID, remaining uncertainty and regressions |

For live sites or Figma, the assistant needs access to the relevant surface. Screenshots are enough for a visual critique. Keep private customer data out of reports. The calculator uses Python 3 and the standard library. No extra package is needed.

## Reproduce the score

From the repository root, run the following fictional example.

```sh
python3 .claude/skills/ux-audit/scripts/score.py 3 3 2 2 3 3 1 2 X 2 --outcome
# Coverage 9/10 | Index 78/100
```

Use X for an untested area. Remove `--outcome` when the primary result was not observed interactively. The index is withheld in that case and whenever coverage falls below seven checks. A blocked step stays flagged even when other ratings are high. Treat the number as a heuristic for this journey only.

## Scope

Version 1 includes one skill with three review modes. It can support a design critique or prepare a handoff. Real user research and accessibility testing still need direct evidence.
