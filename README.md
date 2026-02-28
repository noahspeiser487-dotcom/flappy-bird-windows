# Flappy Bird (Windows) 🐤

Ein einfaches Flappy-Bird-Klon-Projekt in Python mit `pygame`.

## Features

- Klassisches Flappy-Gameplay
- Punktestand + Highscore (lokal gespeichert)
- Start-/Game-Over-Screen
- Windows-Build als `.exe` via PyInstaller

## Voraussetzungen

- Python 3.11+ (Windows)

## Setup

```powershell
cd flappy-bird-windows
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Spiel starten

```powershell
python game.py
```

## Windows EXE bauen

```powershell
pyinstaller --noconfirm --onefile --windowed --name FlappyBird game.py
```

Output:
- `dist\FlappyBird.exe`

## Steuerung

- **Leertaste** oder **Pfeil hoch**: Springen
- **R**: Neustart nach Game Over
- **ESC**: Beenden
