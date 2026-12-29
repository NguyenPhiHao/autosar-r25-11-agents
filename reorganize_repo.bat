@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo ========================================================
echo   AUTOSAR R25-11 Repo Reorganization & Cleanup (SAFE)
echo ========================================================
echo.
echo [1/4] Removing legacy duplicate directories (if present)...

if exist "agents\autosar-docs" (
    echo   - Removing legacy agents\autosar-docs
    rmdir /s /q "agents\autosar-docs"
)

if exist "autosar-r25-11\STM32F407VG_R25-11" (
    echo   - Removing legacy autosar-r25-11\STM32F407VG_R25-11
    rmdir /s /q "autosar-r25-11\STM32F407VG_R25-11"
)

if exist "autosar-r25-11\STM32F407VG\MCAL\00_MCAL-HLD" (
    echo   - Removing legacy MCAL\00_MCAL-HLD
    rmdir /s /q "autosar-r25-11\STM32F407VG\MCAL\00_MCAL-HLD"
)

for %%L in (HLD IPC IP) do (
    for %%M in (port dio) do (
        if exist "agents\prompts-autosar-r25-11\autosar-%%L\%%M-autosar-%%L" (
            echo   - Removing duplicate agents\prompts-autosar-r25-11\autosar-%%L\%%M-autosar-%%L
            rmdir /s /q "agents\prompts-autosar-r25-11\autosar-%%L\%%M-autosar-%%L"
        )
    )
)

echo.
echo [2/4] Ensuring core directories exist...
for %%D in (
    "docs\docs-autosar\autosar_r25_11\04-MCAL"
    "docs\docs-microcontrller"
    "docs\database_autosar"
    "docs\system-analysis-design"
    "agents\state"
    "autosar-r25-11\STM32F407VG\MCAL\HLD-MCAL"
    "autosar-r25-11\STM32F407VG\MCAL\IPC_MCAL"
    "autosar-r25-11\STM32F407VG\MCAL\IP_MCAL"
    "autosar-r25-11\STM32F407VG\Config"
    "autosar-r25-11\STM32F407VG\Common"
    "autosar-r25-11\STM32F407VG\BSW"
    "autosar-r25-11\STM32F407VG\Platform"
    "autosar-r25-11\STM32F407VG\App"
    "autosar-r25-11\STM32F407VG\Tests"
    "autosar-r25-11\STM32F407VG\Build"
) do (
    if not exist %%D mkdir %%D
)

echo.
echo [3/4] Removing local 0-token cache from git tracking (keeps files untouched if present)...
git rm -r --cached docs/database >nul 2>&1

echo.
echo [4/4] Syncing tree with tree_builder.py (if available)...
if exist "env\.venv\Scripts\activate.bat" call "env\.venv\Scripts\activate.bat"
if exist "agents\src-agents\tree_builder.py" (
    python "agents\src-agents\tree_builder.py"
)

echo.
echo DONE! Run "git status" to review changes before committing.
pause
