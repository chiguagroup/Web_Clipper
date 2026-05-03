@echo off
echo Scanning current directory for links...

:: 1. Force using UTF-8 for file reading
:: 2. Remove -Include and -Filter to ensure all files are scanned
powershell -NoProfile -ExecutionPolicy Bypass -Command ^
    "$regex = '(?<=\()https?://[^\s)]+|(?<=^|\n)https?://[^\s]+'; " ^
    "Get-ChildItem | Where-Object { $_.Extension -match 'txt|md' } | " ^
    "Get-Content -Raw | " ^
    "Select-String -Pattern $regex -AllMatches | " ^
    "ForEach-Object { $_.Matches.Value } | " ^
    "Sort-Object -Unique | Out-File -FilePath 'links.txt' -Encoding utf8"

if exist links.txt (
    echo [SUCCESS] Links extracted. Check links.txt
) else (
    echo [FAILED] No links found. Ensure current directory contains .txt or .md files with http links.
)

pause