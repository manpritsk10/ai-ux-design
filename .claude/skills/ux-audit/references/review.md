# Review guide

Use these ten checks in order. For each, record one evidence locator and the reason for its rating. Use X for unknown, inapplicable or insufficiently inspected areas and state why.

| ID | Check | Inspect |
|---|---|---|
| 1 | Orientation | Can the intended role tell where they are, what they can do and what happens next? |
| 2 | Findability | Can they locate the right item and return without losing context? Test local terminology and zero results. |
| 3 | Hierarchy | Does reading order put decision-critical details near the action? Check competing and sticky controls. |
| 4 | Language | Compare button promise with consequence. Check ambiguous dates, currency, units and error instructions. |
| 5 | Input | Can they predict format, distinguish optional fields and avoid duplicate work? Check paste and autofill. |
| 6 | Status | Inspect progress, pending, success and repeated activation. Can they distinguish saved from submitted? |
| 7 | Recovery | Trigger a safe error. Can they identify its source, keep valid entries and retry or exit? |
| 8 | Access | Check keyboard reach, focus visibility and return, accessible names, error announcements and measured contrast. Record individual gaps. |
| 9 | Adaptation | Compare narrow and wide screens, zoom, wrapping and on-screen keyboard obstruction. Check reading direction where relevant. |
| 10 | Trust and control | Can they review commitments, cost, permissions and consequences before choosing? Can they correct mistakes? |

## Score only the inspected journey

Use the worst evidenced material issue per check. Assign each issue a primary check to prevent double penalties. Rate 0 for a blocked step, 1 for substantial difficulty, 2 for minor friction and 3 for verified success. Absence of evidence earns X. Include the ten ratings and coverage. Withhold the overall score for static-only reviews, fewer than seven rated checks or an unobserved primary outcome (success or confirmed block). Otherwise round 100 times the sum divided by three times the rated count to the nearest integer. This is a heuristic index, never a user success rate or accessibility certification.

Run 'python3 scripts/score.py 3 3 2 2 3 3 1 2 X 2 --outcome' only if the primary outcome was observed interactively. Omit the flag otherwise.

## Select the closest scenario

- Storefront — Compare variant, stock, region, price and delivery promises across listing, product, bag and checkout. Change one option. Check that the selected item survives Back. Avoid promising delivery dates without data.
- Onboarding — Separate invited, returning and restricted roles. Trace the destination through sign-in. Check expired links, locked identity fields and a route to correction without disclosing another person's account.
- SaaS — Follow an object from empty state to creation, edit, save and retrieval. Distinguish personal and shared scope. Check what a viewer sees versus an editor.
- Learning — Compare prerequisites, schedule, timezone, fee and commitment before enrolment. Check resume, missed sessions and confirmation.
- Mobile — Repeat an important task with the keyboard open or an enlarged font. Check that fixed actions leave the final field and errors reachable.

## Example handoff • fictional rehearsal

A first-time buyer wants to check delivery before committing. In screenshot 2, the order summary shows AED 180 subtotal and AED 20 shipping. The button says “Pay AED 180”. No total or discount is visible. Preserve the explicit shipping line.

**UX-01 · P1 · Trust and control · High confidence in the mismatch.** The amount due is ambiguous. The actual charge remains unverified. Confirm the pricing rule with payments before changing the label. Use a single total for summary and action. If shipping is additional and no other adjustments apply, show “Total AED 200” and “Pay AED 200”.

**Checkout engineer and designer.** Given that basket, when shipping changes to free, then both totals show AED 180 before payment. Verify that a screen reader announces the update. Ask “What would you expect to be charged today?” Measure correct predictions among participants shown the summary. Track time to answer as a guardrail. Withhold the overall score for this still.
