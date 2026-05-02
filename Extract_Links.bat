@echo off
echo 正在提取当前目录下的链接，请稍候...

:: 1. 强制使用更兼容的正则和文件读取方式
:: 2. 移除了 -Include 改用 -Filter 或直接匹配，确保文件不被漏掉
powershell -NoProfile -ExecutionPolicy Bypass -Command ^
    "$regex = '(?<=\()https?://[^\s)]+|(?<=^|\n)https?://[^\s]+'; " ^
    "Get-ChildItem | Where-Object { $_.Extension -match 'txt|md' } | " ^
    "Get-Content -Raw | " ^
    "Select-String -Pattern $regex -AllMatches | " ^
    "ForEach-Object { $_.Matches.Value } | " ^
    "Sort-Object -Unique | Out-File -FilePath 'links.txt' -Encoding utf8"

if exist links.txt (
    echo [成功] 提取完成！请查看 links.txt
) else (
    echo [失败] 未提取到链接。请确认当前目录下是否有包含 http 链接的 .txt 或 .md 文件。
)

pause
