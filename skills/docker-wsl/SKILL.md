---
name: docker-wsl
description: "Use whenever a task needs Docker or Compose on Kleiton's Windows machine, including when the Windows Docker command is unavailable."
---

# Docker through WSL

## Locate the engine

Resolve Docker and Compose in the task's shell. On Windows inspect the
launcher, since it may forward to WSL. Check `wsl.exe --list --verbose`
and choose the distro that owns the project and engine. Confirm the active
context, any endpoint overrides and the actual server before writes.
Never assume the default context is local.

From PowerShell, set `$distro` to the verified distribution and check:

```powershell
wsl.exe -d $distro -- docker context show
wsl.exe -d $distro -- docker context inspect --format '{{.Endpoints.docker.Host}}'
wsl.exe -d $distro -- docker version
wsl.exe -d $distro -- docker compose version
```

Translate the project root using `wslpath`. Run commands in that directory
with the project's declared Compose files. Diagnose failures before changing
anything. Installing Docker, switching contexts, starting another daemon or
altering WSL settings requires authorization.

PowerShell environment variables are not automatically available to Linux commands. Pass only the task's required variables deliberately, and do not print secrets through command arguments or rendered Compose configuration. Use one shell for Linux pipelines and redirection. Save binary backups inside WSL or use binary-preserving tools.

## Temporary work must be cleaned up

Always clean up resources created for verification, builds, and experiments when the task ends, including after failures or interruption. Leave resources running only when the user requested a persistent result. This is not permission to remove pre-existing resources or application data.

Before creating anything:

- Identify the Docker endpoint and any existing containers, images, volumes, and builders relevant to the task. Treat existing resources as user-owned.
- Use a unique Compose project such as `codex-frs-<run-id>`. Pass the same explicit `-p` and Compose files to every operation. Avoid the repository's default project and fixed container names for temporary verification.
- Record exact task-owned project names, resource IDs, image tags, builders, and temporary paths. Choose ephemeral host ports where possible.
- Plan cleanup in `try/finally` or a shell trap before launching resources. Capture useful failure logs before teardown. Read-only diagnostics need no resource creation or cleanup.

For image builds, prefer an explicitly selected, disposable `docker-container` Buildx builder so its cache can be removed without pruning shared caches. Do not change the machine's default builder with `--use`. Remove the exact task builder afterward with `docker buildx rm`, without `--keep-state` or `--keep-daemon`. Track any images pulled for the builder as well.

At completion:

- Stop and remove task-owned containers and networks. For a new, isolated Compose project, use `down --volumes --remove-orphans` with the original project name and Compose files. Remove volumes only when they were created as disposable task data.
- Remove exact temporary image tags created by the task and any newly pulled images that are no longer needed or used elsewhere. Do not force removal. Remove the disposable builder and confirm its container and cache volume are gone.
- Remove only validated task-owned temporary files and directories. Preserve bind-mounted source, backups, persistent databases, external volumes, and pre-existing images or caches.
- Check for remaining task-labeled resources and inspect `docker system df` when builds or large pulls were involved. Report any resources intentionally retained or cleanup that failed, with the reason.

Never use global `docker system prune`, `docker volume prune`, `docker image prune -a`, or shared-builder cache pruning as routine cleanup. Do not stop unrelated containers, run `wsl --shutdown`, or compact the WSL disk as cleanup. WSL disk compaction is separate machine maintenance and requires explicit authorization.
