@echo off
echo Installing/updating PyInstaller...
python -m pip install -r requirements.txt

echo Building Windows executable...
pyinstaller --onefile --windowed --name FlightReservationApp main.py

echo.
echo Build completed.
echo Executable: dist\FlightReservationApp.exe
pause
