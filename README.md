# Yahoo Account Creator

A lightweight, user-friendly Python GUI application for creating Yahoo accounts using Selenium.

## Features

- Clean, intuitive user interface with modern Tkinter widgets
- Secure login system with demo mode
- Automated Yahoo account creation using Selenium WebDriver
- Progress tracking and detailed logging
- Configurable settings (headless mode, timing)
- Object-oriented architecture for maintainability

## Project Structure

```
yahoo_creator/
├── main.py                 # Application entry point
├── requirements.txt        # Python dependencies
├── README.md               # This file
├── install_helper.bat      # Python installation helper
├── run.bat                 # Application launcher
├── assets/                 # Images and other assets
├── controllers/            # Application logic controllers
│   └── account_controller.py # Selenium account creation controller
├── models/                 # Data models
│   └── account.py          # Account data model
├── ui/                     # User interface components
│   ├── login_window.py     # Login screen
│   └── main_window.py      # Main application window
└── utils/                  # Utility functions
    └── helpers.py          # Validation and helper functions
```

## Installation

1. Ensure you have Python 3.7+ installed on your system
2. Install Google Chrome browser (required for Selenium)
3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Download ChromeDriver from https://chromedriver.chromium.org/ and add it to your PATH

## Usage

1. Launch the application:
   ```
   python main.py
   ```
   Or double-click `run.bat` on Windows

2. Use "Demo Mode" to skip login (for testing)

3. Navigate to the "Account Creation" tab

4. Fill in the required account information

5. Adjust settings in the "Settings" tab if needed:
   - Enable "Headless mode" to run the browser in the background
   - Adjust delay between actions

6. Click "Create Account" to start the automated process

7. View logs in the "Logs" tab to monitor progress

## Requirements

- Python 3.7+
- Selenium WebDriver
- Google Chrome browser
- ChromeDriver
- tkinter (usually included with Python)

## Notes

- This application is for educational purposes only
- Make sure to comply with Yahoo's Terms of Service
- Use responsibly and avoid spamming or abuse
- The application simulates human interaction but should be used ethically