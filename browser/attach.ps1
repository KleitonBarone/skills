param([Parameter(Mandatory)][ValidatePattern('^[a-zA-Z0-9_-]+$')][string]$Session)
$ErrorActionPreference = 'Stop'
$endpoint = & (Get-Command node.exe).Source "$PSScriptRoot\chrome.mjs"
if ($LASTEXITCODE -ne 0) { throw 'Codex Chrome startup failed' }
$cli = (Get-Command playwright-cli).Source
& $cli "-s=$Session" attach "--cdp=$endpoint"
if ($LASTEXITCODE -ne 0) { throw 'Playwright attachment failed' }
& $cli "-s=$Session" tab-new about:blank
if ($LASTEXITCODE -ne 0) { throw 'Could not create task tab' }
