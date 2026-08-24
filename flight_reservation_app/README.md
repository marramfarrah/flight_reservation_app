# Flight Reservation Desktop App

A simple desktop flight reservation system built with Python, Tkinter, and SQLite.

## Features

- Book a flight reservation
- View all reservations
- Edit an existing reservation
- Delete a reservation
- SQLite database storage
- Windows `.exe` packaging with PyInstaller

## Requirements

- Python 3.9 or newer
- Windows for building/testing the `.exe`

Tkinter is included with standard Python installations on Windows.

## Project Structure

```text
flight_reservation_app/
├── main.py
├── database.py
├── home.py
├── booking.py
├── reservations.py
├── flights.db
├── requirements.txt
├── README.md
└── .gitignore
```

## Run the Application

Open a terminal inside the project folder:

```bash
python main.py
```

The application automatically creates `flights.db` and the `reservations` table on first run.

## Build the Windows Executable

Install the required package:

```bash
pip install -r requirements.txt
```

Then run:

```bash
pyinstaller --onefile --windowed --name FlightReservationApp main.py
```

The executable will be generated inside:

```text
dist/FlightReservationApp.exe
```

## GitHub

Initialize Git:

```bash
git init
git add .
git commit -m "Initial Flight Reservation App"
```

Create a public GitHub repository, then connect it:

```bash
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```
