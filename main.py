"""
Main entry point for the Yahoo Account Creator Application
"""

import tkinter as tk
from tkinter import messagebox
import sys
import os

def check_dependencies():
    """Check if required dependencies are available"""
    missing_deps = []
    
    # Check for tkinter
    try:
        import tkinter
    except ImportError:
        missing_deps.append("tkinter")
    
    # Check for selenium
    try:
        import selenium
    except ImportError:
        missing_deps.append("selenium")
    
    if missing_deps:
        root = tk.Tk()
        root.withdraw()  # Hide the root window
        messagebox.showerror(
            "Missing Dependencies",
            f"The following required packages are missing:\n{', '.join(missing_deps)}\n\n"
            "Please run 'pip install -r requirements.txt' to install them."
        )
        root.destroy()
        return False
    
    return True

def main():
    # Check dependencies first
    if not check_dependencies():
        sys.exit(1)
    
    try:
        # Add the current directory to Python path
        sys.path.append(os.path.dirname(os.path.abspath(__file__)))
        
        # Import and run the login window
        from ui.login_window import LoginWindow
        root = tk.Tk()
        app = LoginWindow(root)
        root.mainloop()
    except ImportError as e:
        root = tk.Tk()
        root.withdraw()  # Hide the root window
        messagebox.showerror(
            "Import Error",
            f"Failed to import required modules:\n{str(e)}\n\n"
            "Please ensure all dependencies are installed and the project structure is intact."
        )
        root.destroy()
        sys.exit(1)
    except Exception as e:
        root = tk.Tk()
        root.withdraw()  # Hide the root window
        messagebox.showerror(
            "Application Error",
            f"An unexpected error occurred:\n{str(e)}"
        )
        root.destroy()
        sys.exit(1)

if __name__ == "__main__":
    main()