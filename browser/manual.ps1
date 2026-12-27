param([uri]$Url = 'https://studio.youtube.com/')
$ErrorActionPreference = 'Stop'
if ($Url.Scheme -ne 'https' -or $Url.UserInfo) { throw 'Use an HTTPS sign-in URL without credentials.' }
$chrome = (Get-Item "$env:ProgramFiles\Google\Chrome\Application\chrome.exe").FullName
$profile = Join-Path $PSScriptRoot 'Profile'
$marker = Join-Path $PSScriptRoot 'manual.pid'
$listener = Get-NetTCPConnection -LocalPort 19327 -State Listen -ErrorAction SilentlyContinue
if ($listener) {
    $browser = Get-Process -Id $listener.OwningProcess
    if ($listener.LocalAddress -ne '127.0.0.1' -or $browser.Path -ne $chrome -or
        $browser.CommandLine.Split(' ') -notcontains "--user-data-dir=$profile") {
        throw 'Unexpected debugger owner. Leaving it untouched.'
    }
    # Ask Chrome to save its state and honor any unsaved-work prompts.
    Set-Content -LiteralPath $marker -Value $PID
    if (!$browser.CloseMainWindow() -or !$browser.WaitForExit(12000)) {
        throw 'Close the dedicated Chrome windows manually and retry.'
    }
} elseif (Test-Path $marker) {
    $existing = Get-Process -Id ([int](Get-Content $marker)) -ErrorAction SilentlyContinue
    if ($existing) { throw 'A manual sign-in is already active.' }
}
$manual = Start-Process -FilePath $chrome -ArgumentList @(
    "--user-data-dir=`"$profile`"", '--disable-background-mode', $Url.AbsoluteUri
) -PassThru -ErrorAction Stop
Set-Content -LiteralPath $marker -Value $manual.Id
for ($i = 0; $i -lt 60; $i++) {
    $manual.Refresh()
    if ($manual.HasExited) { throw 'Manual browser exited before opening a window.' }
    if ($manual.MainWindowHandle -ne 0) {
        Write-Output "Manual Chrome ready (PID $($manual.Id)). Close this window after signing in."
        return
    }
    Start-Sleep -Milliseconds 200
}
throw 'No manual Chrome window appeared within 12 seconds.'
