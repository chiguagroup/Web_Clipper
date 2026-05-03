@echo off
setlocal enabledelayedexpansion

echo ----------------------------------------------------
echo [1/2] Scanning all .txt and .md files recursively...
echo ----------------------------------------------------

:: Use PowerShell to extract links
powershell -NoProfile -ExecutionPolicy Bypass -Command ^
    "$regex = '(?<=\()https?://[^\s)]+|(?<=^|\n)https?://[^\s]+'; " ^
    "Get-ChildItem -Include *.txt, *.md -Recurse | " ^
    "Select-String -Pattern $regex -AllMatches | " ^
    "ForEach-Object { $_.Matches.Value } | " ^
    "Sort-Object -Unique > links.txt"

if exist links.txt (
    echo.
    echo [2/2] Extraction complete!
    echo Output file: links.txt
    echo.
    echo First link found:
    set /p firstline=<links.txt
    echo !firstline! ...
) else (
    echo [!] No links found in current directory or subdirectories.
)

echo ----------------------------------------------------
pause