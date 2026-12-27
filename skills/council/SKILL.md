---
name: council
description: Use when explicitly asked to convene a council for three independent assessments.
---

# Council

For implementation work, address known issues and outstanding PR feedback
in scope, then run relevant checks before review. If the user wants to discard the implementation
and explore new ideas, skip fixes to code being replaced.

Use three independent delegates. Assign distinct angles such as correctness,
testing and edge cases. State ownership up front for any parallel edits.

Honor the user's model, provider and effort choices. Otherwise inherit the
active model and provider, preferring high reasoning effort when supported.
Resolve available settings through the current harness before dispatch.
Use native delegation when it supports the request. For T3 delegation,
consult `orchestrator_capabilities` and follow its current routing rules.
Report unavailable requirements without silently substituting a model.

Give each delegate the request and relevant context. For review or feedback,
keep their work read-only. Collect their responses and summarize the useful
findings, disagreements, and recommended next steps.

Do not wait idle. When a result arrives, check its findings against the code
at once and decide what to fix while the other delegates run. Do not edit
files while a delegate still reviews the same checkout. If the user's
instructions mark a delegate as non-blocking, do not wait for it; treat a
late result as feedback and do not record its score.

For a code review, ask each delegate for a score out of 10.
Count each full review pass as one round.
A fresh review after fixes starts a new round.

For code reviews, report the number of rounds and each reviewer's actual
role and score per round. Mark missing scores explicitly. For implementation
work, fix confirmed issues in scope and request a fresh review after fixes.
For read-only requests, report findings without editing.

Do not let repeated reviews result in scope creep. It is your job to fight to
keep scope limited.
