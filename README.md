# Skills

Personal repository for global agent skills and instructions.

## Layout

- `skills/` contains global agent skills. Each skill lives in its own directory and includes a required `SKILL.md` file.
- `AGENTS.md` is the versioned source for global instructions.

## Shared instructions

Locate this checkout with `git rev-parse --show-toplevel`. Point the active
Codex home’s `AGENTS.md` link and Claude’s `CLAUDE.md` import at the same
[global instructions](AGENTS.md). Verify both resolve to this checkout.
Use the client's skills location to expose the [skills directory](skills/).
Keep personal memory, deployment state and local settings outside Git.

## Maintenance

Run `python check.py` from the repository root to validate the global skill
references, skill metadata, local links and runtime assumptions. The same
check runs on pushes and pull requests. Use `python check.py --local` on
the workstation to also check tool availability and shared instruction
paths. It reads local settings without running installers or contacting services.

## Updating skills

Add each real skill under `skills/<skill-name>/` with a required `SKILL.md`.

## Shared Chrome on Windows

The scripts in `browser/` use a dedicated Chrome profile. Install Chrome under Program Files, Node.js 24, PowerShell 7 and pnpm. Run these commands from the repository root in PowerShell. Repeat the copy step after pulling launcher changes.

```powershell
$dir = Join-Path $env:LOCALAPPDATA CodexChrome
New-Item -ItemType Directory -Force $dir | Out-Null
Copy-Item browser/chrome.mjs,browser/manual.ps1 -Destination $dir
pnpm --dir $dir add --save-exact @playwright/mcp@0.0.88 chrome-devtools-mcp@1.12.0
if ($LASTEXITCODE -ne 0) { throw 'Browser tool installation failed' }
$server = (Resolve-Path "$dir/node_modules/chrome-devtools-mcp/build/src/bin/chrome-devtools-mcp.js").Path
$node = (Get-Command node.exe).Source
codex mcp add playwright -- $node "$dir/chrome.mjs" playwright
codex mcp add chrome-devtools -- $node "$dir/chrome.mjs" mcp $server --no-usage-statistics --no-performance-crux
claude mcp add --scope user playwright -- $node "$dir/chrome.mjs" playwright
claude mcp add --scope user chrome-devtools -- $node "$dir/chrome.mjs" mcp $server --no-usage-statistics --no-performance-crux
```

Run the registration commands once for each client you use. Restart the client and list tabs to launch Chrome. Playwright MCP uses `--snapshot-mode none --codegen none` for short responses. Request a snapshot explicitly when needed. Use Chrome DevTools MCP for browser diagnostics.

- Save work in dedicated tabs before running `& "$dir/manual.ps1" https://studio.youtube.com/`. Close the manual window after signing in, then list pages to reconnect.
- Local processes can control signed-in tabs through `127.0.0.1:19327`. Keep the port local and never sync the profile or sign-in state.
