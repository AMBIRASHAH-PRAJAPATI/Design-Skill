# Understand the task

## Classify
| Type | Extra step |
|---|---|
| Bug or visual defect | reproduce and screenshot first |
| Feature in existing product | find the closest existing screen and follow it |
| New product or page | brief (`assets/brief.template.md`), research, direction |
| Redesign | inventory what must survive: content, flows, URLs, analytics, SEO |
| Review only | report findings; change nothing |
| Refactor | behaviour unchanged; tests or screenshots before and after |

## Questions in rounds (adapted from the grilling method)
Use when the brief has open decisions that would change the build, or the user asks to be grilled.
1. Find facts yourself in the code and docs; ask only for decisions.
2. Ask the questions that depend on nothing unanswered, numbered, each with your recommended answer.
3. After answers, ask what they unlocked. At most 3 questions per round for ordinary work; go deeper only when asked.
4. Record decisions and assumptions in the brief.

## Out of scope
Backend architecture, database design, server authentication, infrastructure, native mobile apps and games. Consume their APIs; say so when a request needs them.
