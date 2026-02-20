# This file was requested as "requirement.py" but typically this should be "requirements.txt"
# See requirements.txt for the actual list of modules.

import subprocess
import sys

def install_requirements():
    print("Installing requirements from requirements.txt...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])

if __name__ == "__main__":
    install_requirements()
