"""
Setup script for Yahoo Account Creator
"""

import subprocess
import sys
import os

def install_requirements():
    """Install required packages from requirements.txt"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("All requirements installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error installing requirements: {e}")
        return False
    except FileNotFoundError:
        print("requirements.txt not found. Please run this script from the project directory.")
        return False

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print(f"Python 3.7+ is required. You have Python {version.major}.{version.minor}")
        return False
    return True

def main():
    """Main setup function"""
    print("Yahoo Account Creator - Setup")
    print("=" * 30)
    
    # Check Python version
    if not check_python_version():
        return
    
    # Install requirements
    print("Installing required packages...")
    if install_requirements():
        print("\nSetup completed successfully!")
        print("You can now run the application with: python main.py")
    else:
        print("\nSetup failed. Please check the error messages above.")

if __name__ == "__main__":
    main()