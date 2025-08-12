
#!/usr/bin/env python3
"""
Local RPG Entry Point
Run this to start the CLI client (which will auto-start the backend)
"""

import subprocess
import sys
import os

def main():
    print("🎮 Starting Local RPG...")
    print("This will launch the CLI client which auto-starts the backend.")
    print("Make sure you have set your OPENAI_API_KEY!\n")
    
    # Check if we can import the required modules
    try:
        import fastapi
        import uvicorn
        import httpx
        print("✅ Dependencies found")
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Run: pip install -r requirements.txt")
        sys.exit(1)
    
    # Run the CLI
    try:
        subprocess.run([sys.executable, "cli.py"])
    except KeyboardInterrupt:
        print("\n🛑 Game stopped by user")
    except Exception as e:
        print(f"❌ Error running CLI: {e}")

if __name__ == "__main__":
    main()
