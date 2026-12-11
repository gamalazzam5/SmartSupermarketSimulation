# Compiles and runs the unit tests with the JDK bundled with AnyLogic.
$ErrorActionPreference = 'Stop'
$jdk = 'C:\Program Files\AnyLogic 8.9 Personal Learning Edition\jre\bin'
$root = Split-Path $PSScriptRoot -Parent
$out = Join-Path $env:TEMP 'supermarket-tests'
New-Item -ItemType Directory -Force $out | Out-Null
& "$jdk\javac.exe" -d $out (Get-ChildItem "$root\src\*.java").FullName "$PSScriptRoot\DomainTests.java"
if ($LASTEXITCODE -ne 0) { exit 1 }
& "$jdk\java.exe" -cp $out DomainTests
exit $LASTEXITCODE
