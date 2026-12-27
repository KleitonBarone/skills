---
name: file-pr
description: "Use when asked to file, open, or create a pull request."
---

# File PR

Check for an existing PR from the same source repository and branch.
Resolve the base using the shared PR instructions. Fetch the verified target,
incorporate its latest changes and review the final three-dot diff against
that target before opening. Set the base explicitly when filing.

PR titles usually become commit messages, so follow the repository's title conventions. Look at recently merged PRs and Git history for examples. Prefer a concise, human-readable title that explains why the change matters:

BAD
> ❌ perf(server): negotiate permessage-deflate on the websocket

GOOD
> ✅ perf(server): cut websocket frame size by 70%+ with gzipping

Make sure to follow a template for the PR description if the repo has one.
Open the description with a simple explanation of the problem based on the
user's original prompt, then briefly explain the solution. Do not lead with an
implementation inventory:

BAD
> ❌ Removed implicit workspace carry-over from every "new thread" entry point (cmd+n / cmd+shift+o, sidebar v1/v2 buttons, command palette). New threads inherit only the project from context; branch, worktree, and env mode always come from the configured defaults. Deleted buildContextualThreadOptions, startNewThreadInProjectFromContext, and the v1 sidebar's seed-context machinery.

GOOD
> ✅ My "new worktree" default was ignored when starting new threads on existing worktrees. Super unintuitive. Now your preferences always apply.

Default to a draft unless the user specifies otherwise. If the user also asked to babysit it, continue with the 'babysit-pr' skill.
