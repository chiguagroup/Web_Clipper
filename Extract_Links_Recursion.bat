@echo off
setlocal enabledelayedexpansion

echo ----------------------------------------------------
echo [1/2] 正在扫描 .txt 和 .md 文件提取链接...
echo ----------------------------------------------------

:: 调用 PowerShell 执行正则提取
powershell -NoProfile -ExecutionPolicy Bypass -Command ^
    "$regex = '(?<=\()https?://[^\s)]+|(?<=^|\n)https?://[^\s]+'; " ^
    "Get-ChildItem -Include *.txt, *.md -Recurse | " ^
    "Select-String -Pattern $regex -AllMatches | " ^
    "ForEach-Object { $_.Matches.Value } | " ^
    "Sort-Object -Unique > links.txt"

if exist links.txt (
    echo.
    echo [2/2] 提取完成！
    echo 结果已保存至: links.txt
    echo.
    echo 提取到的部分链接预览:
    set /p firstline=<links.txt
    echo !firstline! ...
) else (
    echo [!] 未在当前目录及子目录中找到任何链接。
)

echo ----------------------------------------------------
pause
