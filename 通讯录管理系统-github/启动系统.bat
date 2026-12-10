@echo off
setlocal EnableExtensions
chcp 65001 >nul

rem ============================================================
rem  Address Book Management System - Launcher
rem  Launch the Swing GUI using the system JDK 17 on PATH
rem ============================================================

set "ROOT=%~dp0"
set "CP=%ROOT%out;%ROOT%config;%ROOT%lib\*"

echo ============================================================
echo   Address Book Management System
echo ============================================================

rem --- Check java is available ---
where java >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Java not found on PATH.
    echo         Please install JDK 17 and add it to the system PATH.
    pause
    exit /b 1
)

echo [INFO] Launching the application...
echo ============================================================
java -Dfile.encoding=UTF-8 -cp "%CP%" com.addressbook.AddressBookApp

if errorlevel 1 (
    echo.
    echo [ERROR] The application exited with an error.
    echo         Please check the database connection in config\db.properties
    echo         and make sure MySQL is running and reachable.
    pause
)
endlocal
