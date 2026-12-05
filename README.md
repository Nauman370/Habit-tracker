 Life Tracker (Habit Tracker)

A desktop Habit Tracker application built with Python and Tkinter to help track daily habits, monitor streaks, and stay consistent.

## Features

- **Add Habits:** Create new daily habits directly from the interface.
- **Streak Tracking:** Check off completed habits to automatically increment your streak and record the completion date.
- **Persistent Storage:** All habits, streaks, and completion dates are saved locally in a `habit.csv` file.
- **Clear Data:** Easily reset and clear all saved habits with a single click.
- **Custom Background:** Supports a resizable background image (`images.png`) that adapts to the window size.

## Project Structure

```text
Habit-tracker/
├── main.py        # Tkinter GUI application
├── app.py         # CSV data handling & CLI version
├── habit.csv      # Stores habit names, streaks, and last completed dates
└── images.png     # Background image for the GUI
```

## Prerequisites

- Python 3.x
- Pillow (`PIL`) for handling the background image

Install the required dependency:
```bash
pip install pillow
```

## How to Run

### Run via Python
1. Clone the repository:
   ```bash
   git clone https://github.com
   cd Habit-tracker
   ```
2. Run the GUI application:
   ```bash
   python main.py
   ```
   *(Optional)* To run the terminal/CLI version instead:
   ```bash
   python app.py
   ```

## Building a Standalone `.exe` (Windows)

You can package this project into a standalone executable using **PyInstaller**:

1. Install PyInstaller:
   ```bash
   python -m pip install pyinstaller
   ```
2. Build the executable:
   ```bash
   python -m PyInstaller --noconsole --onefile --add-data "images.png;." main.py
   ```
3. Navigate to the `dist/` folder and run `main.exe`. *(Ensure `images.png` is in the same directory if not bundled via `resource_path`).*
