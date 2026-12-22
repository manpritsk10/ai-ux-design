# Kalsify Design

**13 specialist skills for Claude Code and Codex**  
By Manprit Kalsi · Kalsify

Pick a question below. Open the skill to inspect its method, or copy the command into Claude Code with your own brief.

## Run from the command line

With Git and a configured Claude Code installation, run these commands in a new directory.

```sh
git clone https://github.com/manpritsk10/ai-ux-design.git
cd ai-ux-design
claude
```

Review the project before accepting workspace trust. In Claude Code, try this prompt.

```text
/ux-writing Rewrite an expired invitation screen. Only the workspace owner can issue a new link.
```

For Codex on macOS or Linux, run the following from a fresh clone's root. This creates a project-local copy and stops if the destination already exists.

```sh
mkdir -p .agents && mkdir .agents/skills && cp -R .claude/skills/. .agents/skills/ && codex
```

Inside Codex, try `$ux-writing Rewrite an expired invitation screen.` For another project, copy only the desired skill folder into its skills directory. The source files are in `.claude/skills/`. Keep existing folders of the same name intact. Access to Figma, websites and rendering tools depends on your environment.

## Contribute a change

Use a separate working directory for your fork. With GitHub CLI installed and authenticated, run the following.

```sh
gh repo fork manpritsk10/ai-ux-design --clone
cd ai-ux-design
git switch -c improve-ux-writing
```

Edit `.claude/skills/ux-writing/SKILL.md` and try it on a fictional brief. Review your diff for private material before committing. Adjust the path and branch for a different specialist.

```sh
git diff -- .claude/skills/ux-writing/SKILL.md
git add .claude/skills/ux-writing/SKILL.md
git commit -m "Improve UX writing guidance"
git push -u origin improve-ux-writing
gh pr create --repo manpritsk10/ai-ux-design --base main --web
```

Include the example prompt and expected improvement in your pull request. Keep client information and credentials out of public forks and submissions.

## Choose a specialist

| Specialist | Example request |
| --- | --- |
| [Branding Expert](.claude/skills/brand-strategy/SKILL.md) | `/brand-strategy` position a design mentorship programme for mid-career designers. |
| [Expert Copywriter](.claude/skills/expert-copy/SKILL.md) | `/expert-copy` write launch copy for a live portfolio critique with a booking CTA. |
| [Graphic Designer](.claude/skills/graphic-design/SKILL.md) | `/graphic-design` design a portrait workshop poster and adapt it for a square post. |
| [Content Writer](.claude/skills/content-writer/SKILL.md) | `/content-writer` turn workshop notes into a practical article for junior designers. |
| [UX Researcher](.claude/skills/ux-research/SKILL.md) | `/ux-research` plan interviews about why new members leave onboarding. |
| [Design System Expert](.claude/skills/design-system/SKILL.md) | `/design-system` turn three inconsistent button styles into a reusable component spec. |
| [UI Design Expert](.claude/skills/ui-design/SKILL.md) | `/ui-design` design a responsive dashboard for a first-time workspace owner. |
| [Interaction Designer](.claude/skills/interaction-design/SKILL.md) | `/interaction-design` specify a save interaction that handles retries and slow responses. |
| [UX Writer](.claude/skills/ux-writing/SKILL.md) | `/ux-writing` rewrite an expired invitation message and its recovery actions. |
| [Accessibility Specialist](.claude/skills/accessibility-review/SKILL.md) | `/accessibility-review` review a checkout form for keyboard and assistive technology barriers. |
| [Information Architect](.claude/skills/information-architecture/SKILL.md) | `/information-architecture` reorganise a store menu so shoppers can browse by product type and occasion. |
| [Usability Testing Specialist](.claude/skills/usability-testing/SKILL.md) | `/usability-testing` prepare a moderated mobile checkout test with a scorecard. |
| [UX Audit](.claude/skills/ux-audit/SKILL.md) | `/ux-audit` prioritise issues in a guest checkout and give acceptance tests. |

## Combine skills on one brief

**Launching a new service**  
Start with Branding Expert to choose an audience and promise. Give the approved positioning and verified offer to Expert Copywriter for a landing page. Hand the final copy to Graphic Designer for campaign layouts. Ask Content Writer for an educational article based on a worked example.

**Improving onboarding**  
Give UX Researcher the decision and existing evidence. Bring the resulting tasks to Information Architect, then ask UI Design Expert for the screens. Use Interaction Designer for transitions and UX Writer for messages. Have Design System Expert identify reusable patterns. Check access with Accessibility Specialist and plan a study with Usability Testing Specialist. Ask UX Audit to prioritise the observed problems and retest the changes.

These are independent commands. Pass the approved output of each step to the next. Remove personal details from research notes before sharing them.

## UX Audit worked example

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
