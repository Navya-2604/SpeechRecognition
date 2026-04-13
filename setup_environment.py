"""
Setup script to fix environment PATH for ffmpeg
Run this once to fix the issue
"""

import os
import sys
from pathlib import Path

def setup_environment():
    """Add Homebrew to PATH environment"""
    
    homebrew_paths = [
        "/opt/homebrew/bin",
        "/opt/homebrew/sbin",
        "/usr/local/bin",
    ]
    
    # Get current PATH
    current_path = os.environ.get('PATH', '')
    
    # Add Homebrew paths if not already present
    for path in homebrew_paths:
        if path not in current_path:
            os.environ['PATH'] = f"{path}:{current_path}"
    
    print("✓ Environment PATH updated")
    print(f"PATH: {os.environ['PATH'][:100]}...")
    
    # Verify ffmpeg is available
    import subprocess
    try:
        result = subprocess.run(['ffmpeg', '-version'], capture_output=True, timeout=5)
        if result.returncode == 0:
            version_line = result.stderr.decode().split('\n')[0]
            print(f"✓ FFmpeg found: {version_line}")
            return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False
    
    return False


if __name__ == "__main__":
    if setup_environment():
        print("\n✓ Setup complete! FFmpeg is ready.")
        sys.exit(0)
    else:
        print("\n✗ FFmpeg setup failed")
        sys.exit(1)
