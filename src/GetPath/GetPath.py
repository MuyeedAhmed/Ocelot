import sys
import os
import subprocess

if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    main_path = os.path.join(script_dir, "..", "main.py")
    subprocess.run([sys.executable, main_path, "trace"] + sys.argv[1:], check=True)
