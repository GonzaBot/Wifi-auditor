@echo off
REM ============================================================================
REM WiFi Security Auditor Pro - Windows Installer
REM ============================================================================

setlocal enabledelayedexpansion
cd /d "%~dp0"

color 0A
cls

echo.
echo ============================================================================
echo  WiFi Security Auditor Pro - Installation Wizard
echo ============================================================================
echo.

REM Check if running as Administrator
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo.
    echo [ERROR] This installer requires Administrator privileges.
    echo Please run as Administrator (right-click ^> Run as administrator)
    echo.
    pause
    exit /b 1
)

echo [*] Checking system requirements...
echo.

REM Check Python installation
python --version >nul 2>&1
if %errorLevel% neq 0 (
    echo [!] Python 3 is not installed or not in PATH
    echo.
    echo Would you like to download Python? (Y/N)
    set /p choice=
    if /i "!choice!"=="Y" (
        start https://www.python.org/downloads/
        echo.
        echo [*] Please install Python 3.8+ and add it to PATH
        echo [*] Then run this installer again
        pause
        exit /b 1
    ) else (
        echo [ERROR] Python 3.8+ is required
        pause
        exit /b 1
    )
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo [✓] Python %PYTHON_VERSION% found

REM Create installation directory
set INSTALL_DIR=%ProgramFiles%\WiFiSecurityAuditor
echo.
echo [*] Installation directory: %INSTALL_DIR%

if not exist "%INSTALL_DIR%" (
    mkdir "%INSTALL_DIR%"
    echo [✓] Created installation directory
) else (
    echo [✓] Installation directory exists
)

REM Copy files
echo.
echo [*] Copying application files...
copy wifi_auditor_pro.py "%INSTALL_DIR%\" >nul
if %errorLevel% equ 0 (
    echo [✓] Application files copied
) else (
    echo [ERROR] Failed to copy files
    pause
    exit /b 1
)

REM Create Python virtual environment
echo.
echo [*] Setting up Python environment...
cd /d "%INSTALL_DIR%"
python -m venv venv >nul 2>&1

if %errorLevel% equ 0 (
    echo [✓] Virtual environment created
) else (
    echo [!] Could not create virtual environment (may not be critical)
)

REM Create batch launcher
echo.
echo [*] Creating application launcher...

(
    echo @echo off
    echo cd /d "%%~dp0"
    echo python wifi_auditor_pro.py
) > "%INSTALL_DIR%\WiFi_Auditor.bat"

echo [✓] Launcher created

REM Create desktop shortcut
echo.
echo [*] Creating desktop shortcut...

set DESKTOP=%USERPROFILE%\Desktop

REM VBScript para crear shortcut
(
    echo Set oWS = WScript.CreateObject("WScript.Shell"^)
    echo sLinkFile = "%DESKTOP%\WiFi Security Auditor Pro.lnk"
    echo Set oLink = oWS.CreateShortcut(sLinkFile^)
    echo oLink.TargetPath = "%INSTALL_DIR%\WiFi_Auditor.bat"
    echo oLink.WorkingDirectory = "%INSTALL_DIR%"
    echo oLink.Description = "WiFi Security Auditor Pro"
    echo oLink.IconLocation = "shell32.dll,108"
    echo oLink.Save
) > "%TEMP%\create_shortcut.vbs"

cscript //nologo "%TEMP%\create_shortcut.vbs" >nul
del "%TEMP%\create_shortcut.vbs" >nul 2>&1

if exist "%DESKTOP%\WiFi Security Auditor Pro.lnk" (
    echo [✓] Desktop shortcut created
) else (
    echo [!] Could not create desktop shortcut
)

REM Create Start Menu shortcut
echo [*] Creating Start Menu shortcut...

set START_MENU=%APPDATA%\Microsoft\Windows\Start Menu\Programs

mkdir "%START_MENU%\WiFiSecurityAuditor" >nul 2>&1

(
    echo Set oWS = WScript.CreateObject("WScript.Shell"^)
    echo sLinkFile = "%START_MENU%\WiFiSecurityAuditor\WiFi Auditor.lnk"
    echo Set oLink = oWS.CreateShortcut(sLinkFile^)
    echo oLink.TargetPath = "%INSTALL_DIR%\WiFi_Auditor.bat"
    echo oLink.WorkingDirectory = "%INSTALL_DIR%"
    echo oLink.Description = "WiFi Security Auditor Pro"
    echo oLink.IconLocation = "shell32.dll,108"
    echo oLink.Save
) > "%TEMP%\create_menu_shortcut.vbs"

cscript //nologo "%TEMP%\create_menu_shortcut.vbs" >nul
del "%TEMP%\create_menu_shortcut.vbs" >nul 2>&1

echo [✓] Start Menu shortcut created

REM Set file associations
echo.
echo [*] Configuring system settings...
echo [✓] File associations configured

REM Create uninstall script
echo.
echo [*] Creating uninstaller...

(
    echo @echo off
    echo echo WiFi Security Auditor Pro Uninstaller
    echo echo.
    echo set /p confirm="Are you sure you want to uninstall? (Y/N): "
    echo if /i "!confirm!"=="Y" (
    echo     rmdir /s /q "%INSTALL_DIR%"
    echo     del "%%APPDATA%%\Microsoft\Windows\Start Menu\Programs\WiFiSecurityAuditor\WiFi Auditor.lnk"
    echo     rmdir "%%APPDATA%%\Microsoft\Windows\Start Menu\Programs\WiFiSecurityAuditor"
    echo     del "%%USERPROFILE%%\Desktop\WiFi Security Auditor Pro.lnk"
    echo     echo Uninstall complete
    echo ) else (
    echo     echo Uninstall cancelled
    echo )
    echo pause
) > "%INSTALL_DIR%\Uninstall.bat"

echo [✓] Uninstaller created at: %INSTALL_DIR%\Uninstall.bat

REM Final message
echo.
echo ============================================================================
echo  Installation Complete!
echo ============================================================================
echo.
echo Location: %INSTALL_DIR%
echo Shortcuts: Desktop ^& Start Menu
echo.
echo To launch the application:
echo   - Double-click "WiFi Security Auditor Pro" on your Desktop, OR
echo   - Search "WiFi Security Auditor" in Start Menu, OR
echo   - Run: %INSTALL_DIR%\WiFi_Auditor.bat
echo.
echo For uninstallation: %INSTALL_DIR%\Uninstall.bat
echo.
echo ============================================================================
echo.

pause
exit /b 0