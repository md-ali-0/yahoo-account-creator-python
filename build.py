"""
Build script for Yahoo Account Creator
"""

import subprocess
import sys
import os

def build_application():
    """Build the application using PyInstaller"""
    try:
        # Create the build command
        cmd = [
            sys.executable, "-m", "PyInstaller",
            "--onefile",  # Create a single executable file
            "--windowed",  # No console window (Windows)
            "--name", "YahooAccountCreator",
            "--icon", "NONE",  # No icon for now
            "--add-data", "config.json;.",  # Include config file
            "--add-data", "assets;assets",  # Include assets folder if it exists
            "main.py"
        ]
        
        print("Building application...")
        print("Command:", " ".join(cmd))
        
        # Run the build command
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print("Build completed successfully!")
            print("Executable created in 'dist' folder")
            return True
        else:
            print("Build failed!")
            print("Error output:")
            print(result.stderr)
            return False
            
    except Exception as e:
        print(f"Error during build: {e}")
        return False

def main():
    """Main build function"""
    print("Yahoo Account Creator - Build Script")
    print("=" * 40)
    
    # Make sure we're in the right directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    # Build the application
    if build_application():
        print("\nBuild completed successfully!")
        print("You can find the executable in the 'dist' folder")
    else:
        print("\nBuild failed. Please check the error messages above.")

if __name__ == "__main__":
    main()