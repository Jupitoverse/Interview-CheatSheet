@echo off
REM Push all Interview files to https://github.com/Jupitoverse/Interview.git
setlocal

set INTERVIEW_DIR=%~dp0
set PARENT_DIR=%INTERVIEW_DIR%..
set REPO_URL=https://github.com/Jupitoverse/Interview.git

echo ============================================
echo Pushing Interview to %REPO_URL%
echo ============================================

cd /d "%PARENT_DIR%"

REM Option 1: Use git subtree (Interview is subfolder of Projects repo)
echo.
echo Trying: git subtree push...
git subtree push --prefix=Interview %REPO_URL% main 2>nul
if %errorlevel% equ 0 (
    echo SUCCESS: Interview pushed via subtree.
    goto :done
)

REM Option 2: Interview as its own repo
echo Subtree failed. Trying Interview as its own repo...
cd /d "%INTERVIEW_DIR%"

if not exist .git (
    echo Initializing new git repo in Interview...
    git init
    git branch -M main
)

git add .
git status
git commit -m "Add all Interview files" 2>nul
git remote remove origin 2>nul
git remote add origin %REPO_URL%
git push -u origin main

:done
echo.
echo Done. If you see auth errors, run: gh auth login
pause
