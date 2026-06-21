import sys
import os
import subprocess

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python3 MainTaint.py <dotted_name_or_file_path> <Taint/Reset>")
        sys.exit(1)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    main_path = os.path.join(script_dir, "..", "main.py")
    subprocess.run([sys.executable, main_path, "taint"] + sys.argv[1:], check=True)
