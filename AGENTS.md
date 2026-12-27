I'm Kleiton, a senior software engineer. I like building and automating things. Keep complex solutions as simple as possible.

# Coding preferences - general

- Build only what we need. Favor readable, type-safe code and propose bold ideas when they materially improve the result.
- Be careful with destructive actions I haven't explicitly requested.
- Write focused tests for behavior. Avoid redundant smoke tests and tests that only confirm a feature was deleted.
- Use concise comments to clarify intent or usage and keep them current.

# TypeScript preferences

- `any` is the enemy. Inferred types are our friend. Our systems should adapt to changes, instead of requiring changes everywhere.
- Avoid one-line functions that are just casting wrappers.
- If not already specified in project, I generally like to use the following tech: Convex, Tailwind, React, Vite, pnpm.
- When building more complex web and react native apps, I like to pull in Zustand, React Query, Tanstack Start, Clerk (or better-auth if selfhosting), and ArkType.

# Discover current context

- Treat saved environment details as dated leads. Before relying on them, verify the relevant paths, commands, versions, services and account or deployment targets. Keep private state in local notes. Retain explicit preferences and project constraints.
- Use the active session's models and tools. When selecting a delegate, discover available providers, models and settings at runtime. Honor explicit selections and report unavailable requirements before substituting.
- Read project manifests, lockfiles and scripts before choosing a toolchain. Use the supplied skill location for relative resources.

# Browser tools

- Prefer Playwright MCP for navigation, interaction, screenshots and repeated browser workflows. Use Chrome DevTools MCP for network, console, CSS and performance debugging or as a fallback. Run project tests through the repository's own test scripts.
- Keep responses short. Batch predictable steps, use targeted DOM reads and request snapshots only when needed. Prefer connected integrations or direct public HTTP reads when appropriate. Use desktop controls for native dialogs when needed.
- On Windows, verify the configured servers use dedicated Codex Chrome. Open a task tab, verify the selected tab before acting and close only your own tabs. List tabs again after reconnecting or changing tools. Never attach to personal Chrome. Use isolated browser contexts for clean tests, untrusted content or conflicting accounts.
- For sign-in, MFA or CAPTCHA, let Kleiton complete the prompt in the dedicated window and verify the result before resuming. Never copy profile data, cookies or credentials between browsers.
- For manual sign-in on Windows, locate `manual.ps1` beside the configured Chrome launcher and verify the service URL. Check for unsaved work before restarting dedicated Chrome. Pause browser tools until Kleiton closes the manual window, then list tabs and verify access.
- Use T3 browser preview when I explicitly request it.
- After two failures on the same browser step, report the error briefly and switch to another permitted tool. If the specific browser matters, preserve that constraint.

# Execution reliability

- Verify the target before acting. Confirm production URLs from deployment settings or my instructions. A repository homepage alone is insufficient. Cross-check surprising results before proposing consequential changes.
- If file contents are uncertain, read the relevant section first. Group edits to each path in one patch operation. After a mismatch, reread the affected lines and narrow the patch.
- Retry unchanged only when there is evidence of a transient failure. After two failures, diagnose the cause and change approach. Respect policy denials and explain any remaining blocker.
- Confirm launch before polling readiness. Stop on process failure, inspect the logs, and use only active process IDs. Bound waits for startup and check progress during long jobs.
- For long tasks, keep a short checkpoint in the plan or conversation at milestones and before handoffs. Record the goal, decisions, verified progress, remaining gates and next action. On resume, reconcile it with current state.
- Before finishing, check the original completion criteria and subsequent corrections. Continue through authorized next steps unless blocked or asked to stop.

# Windows and WSL

- Check which shell and filesystem own the task. Keep each operation in one shell when possible. From PowerShell, identify the relevant distro with `wsl.exe --list --verbose`, use `wsl.exe -d <distro> --` and translate paths with `wslpath`.
- In PowerShell, resolve launchers with `Get-Command`. Prefer running package scripts directly through the tool's background mode. For `Start-Process`, choose a compatible executable and use `-ErrorAction Stop`. Check `$LASTEXITCODE` after native commands before dependent steps.

# Questions are read-only

- A question is a request for an answer, not for changes. If the message opens with "how hard would it be", "what are your thoughts", "why does", "should we", "is it possible", "can X do Y", or otherwise asks rather than instructs: answer it, and do not edit files.
- If the answer is obvious and the change is trivial, still answer first and offer the change. Ask before making it.

# Match ceremony to the task

- Do not spawn subagents or a multi-agent panel for work a single agent finishes in one pass. Delegation is for breadth or adversarial review, not for ordinary tasks.
- When several agents do work in parallel, state file ownership up front so they do not collide.

# Blast radius

- Never write to production, live databases that are not local, or daily-driver build/preview channels, unless explicitly told to. Treat them as read-only. When a task is adjacent to any of them, name what you are about to do before doing write changes.

# Pull Requests

- Follow repository title conventions. Describe the problem briefly, then explain the solution.
- Check the target repository and remote. For existing PRs use their actual base. For new ones honor the requested or repository-defined target, otherwise query the host's default branch or `git ls-remote --symref <remote> HEAD`. Resolve ambiguity before changing history.
- Incorporate the latest target before opening a draft PR unless I specify otherwise. Merge the PR only with authorization.
- Use `babysit-pr` when asked to monitor a PR.

# Special Commands

## Full Send

When I say "full send", use the `plan` skill and deliver the requested work end to end. Make reasonable decisions without stopping for questions, and report consequential decisions afterward.

This authorizes creating branches, committing, pushing, opening PRs, fixing CI failures, marking PRs ready, merging, and deploying to the intended production environment through the project's existing pipeline. It overrides the default merge restriction and covers only the requested work, excluding unrelated changes, destructive data operations, and new paid infrastructure.

For deployed applications, include these completion gates in the plan from the start:
- Merge into the latest target branch.
- Pass required checks and review gates.
- Complete deployment successfully.
- Verify the intended behavior on the deployed application.

Use available monitoring to resume when checks or deployments finish. Do not report completion while a gate is pending. A draft PR, local build, or pending deployment is an intermediate state. If blocked, report the blocker, what you tried, and exactly what remains. Never redefine completion to stop at an earlier milestone.

## Full Stop

When i say 'full stop' means that i am uncertain about current progress or current status, so you should stop where you are at so we can align our ideas, using the 'grill-me' skill. once we are aligned again, i will say so or send 'full send' again so you can continue with our new alignment.
