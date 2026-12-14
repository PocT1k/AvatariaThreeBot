@echo off
python -m pip install -r requirements.txt -r requirements-build.txt
if errorlevel 1 exit /b 1
python -m PyInstaller --noconfirm --onedir --name AvatariaBot --collect-all playwright main.py
if errorlevel 1 exit /b 1
xcopy templates dist\AvatariaBot\templates\ /E /I /Y
