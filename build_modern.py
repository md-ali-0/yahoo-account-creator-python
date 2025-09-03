"""
Build script for Yahoo Account Creator - Modern UI Version
"""

import subprocess
import sys
import os
import shutil

def build_application():
    """Build the application using PyInstaller"""
    try:
        # Clean up previous build files
        dist_path = os.path.join(os.getcwd(), "dist")
        build_path = os.path.join(os.getcwd(), "build")
        spec_path = os.path.join(os.getcwd(), "YahooAccountCreatorModern.spec")
        
        # Check if executable is running
        exe_path = os.path.join(dist_path, "YahooAccountCreatorModern.exe")
        if os.path.exists(exe_path):
            try:
                # Try to open the file to see if it's in use
                with open(exe_path, "rb"):
                    pass
                # If we get here, the file is not in use, so we can remove it
                os.remove(exe_path)
                print("Removed existing executable")
            except PermissionError:
                print("Error: The existing executable is currently running.")
                print("Please close the application and try again.")
                return False
            except Exception as e:
                print(f"Warning: Could not check executable status: {e}")
        
        # Remove existing files
        try:
            if os.path.exists(dist_path) and not os.listdir(dist_path):
                shutil.rmtree(dist_path)
                print("Cleaned dist folder")
                
            if os.path.exists(build_path):
                shutil.rmtree(build_path)
                print("Cleaned build folder")
                
            if os.path.exists(spec_path):
                os.remove(spec_path)
                print("Cleaned spec file")
        except PermissionError:
            print("Permission denied: Cannot remove existing build files.")
            print("Please close any running instances of the application and try again.")
            return False
        except Exception as e:
            print(f"Error cleaning build files: {e}")
            return False
        
        # PyInstaller command
        cmd = [
            sys.executable, "-m", "PyInstaller",
            "--onefile",  # Single executable file
            "--windowed",  # No console window
            "--name", "YahooAccountCreatorModern",  # Executable name
            # "--icon", "assets/icon.ico",  # Icon file (if exists)
            "--add-data", "config.json;.",  # Include config file
            "--add-data", "assets;assets",  # Include assets folder
            "--hidden-import", "selenium",  # Include selenium
            "--hidden-import", "tkinter",  # Include tkinter
            "--distpath", "dist_modern",  # Output to different directory
            "main.py"  # Main script to build
        ]
        
        # Run PyInstaller
        print("Building application...")
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print("Build successful!")
            print("Executable created in 'dist' folder")
            return True
        else:
            print("Build failed!")
            print("Error output:")
            print(result.stderr)
            return False
            
    except Exception as e:
        print(f"Build error: {e}")
        return False

def check_pyinstaller():
    """Check if PyInstaller is installed"""
    try:
        import PyInstaller
        return True
    except ImportError:
        print("PyInstaller not found. Installing...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
            return True
        except Exception as e:
            print(f"Failed to install PyInstaller: {e}")
            return False

def main():
    """Main build function"""
    print("Yahoo Account Creator - Build Script")
    print("=" * 40)
    
    # Check if PyInstaller is installed
    if not check_pyinstaller():
        print("Cannot build without PyInstaller")
        return
    
    # Build the application
    if build_application():
        print("\nBuild completed successfully!")
        print("You can find the executable in the 'dist' folder")
    else:
        print("\nBuild failed!")

if __name__ == "__main__":
    main()