---
name: babysit-pr
description: "Use when asked to monitor, watch, or babysit a pull request through review and CI."
---

# Babysit PR

Use the host's PR monitoring tools when available. Otherwise check for updates
at reasonable intervals while monitoring is requested.

Track required checks against the current head commit. Revisit unresolved
threads across pushes, even if comments predate the latest push. Check each
claim against current code. Distinguish fixed or obsolete issues from open
ones, and infrastructure failures from code failures.

Track the PR's actual base repository and branch. Recheck them after a
retarget. Synchronize when necessary and authorized, then verify the new head.
If an overlapping PR makes this one obsolete, stop monitoring, report it to the user, and ask before closing the PR unless closure was explicitly authorized.

Fix confirmed issues and CI failures in scope. When authorized, explain
dismissed bot feedback and resolve the thread. Ask before replying to humans
unless the user already delegated those replies.

Stay quiet while nothing changes. Finish only after confirming required
checks, outstanding feedback and review gates on the latest head. Follow any
authorized merge and deployment through the requested completion gates.
Report blockers or readiness when further action needs authorization.
