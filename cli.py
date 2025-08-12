
#!/usr/bin/env python3
"""
Local RPG / Analyst — Terminal CLI
- Auto-detects/runs the FastAPI backend (Uvicorn) on a free port
- Sends your turns to POST /turn and prints returned prose
- Commands: /save <id>, /quit
"""

import os
import sys
import time
import socket
import shlex
import subprocess
import httpx
import requests
from dotenv import load_dotenv

# --------------------
# Config / env
# --------------------
load_dotenv()
HOST = "127.0.0.1"
CANDIDATE_PORTS = [8080, 8000, 8010, 8011, 9000]   # change as you like
DEFAULT_SAVE_ID = os.getenv("SAVE_ID", "cli_demo")
UVICORN_CMD_ENV = os.getenv("UVICORN_CMD", "uvicorn app.main:app --host 127.0.0.1 --port {port} --reload")

# --------------------
# Backend helpers
# --------------------
def is_server_running(port: int) -> bool:
    try:
        r = requests.get(f"http://{HOST}:{port}/health", timeout=1.5)
        return r.status_code < 400
    except requests.RequestException:
        return False

def port_in_use(port: int) -> bool:
    try:
        with socket.create_connection((HOST, port), timeout=0.5):
            return True
    except OSError:
        return False

def find_port():
    # Prefer an already-running server
    for p in CANDIDATE_PORTS:
        if is_server_running(p):
            return p, True
    # Otherwise pick first free port
    for p in CANDIDATE_PORTS:
        if not port_in_use(p):
            return p, False
    # Fallback to the last candidate
    return CANDIDATE_PORTS[-1], False

def start_server_on_port(port: int) -> bool:
    cmd_str = UVICORN_CMD_ENV.format(port=port)
    try:
        # Launch uvicorn detached
        subprocess.Popen(shlex.split(cmd_str), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except FileNotFoundError:
        print("[error] uvicorn not found. Make sure dependencies are installed.")
        return False
    # wait up to ~10s for server to come up
    for _ in range(20):
        if is_server_running(port):
            return True
        time.sleep(0.5)
    return False

def ensure_backend() -> str:
    port, running = find_port()
    if running:
        return f"http://{HOST}:{port}"
    print(f"[info] No server detected. Starting on port {port}…")
    if start_server_on_port(port):
        print("[info] Backend started.")
        return f"http://{HOST}:{port}"
    raise RuntimeError("Failed to start backend automatically")

# --------------------
# Game loop
# --------------------
def main():
    print("🎮 Local RPG / Analyst — CLI")
    print("Type '/quit' to exit, '/save <id>' to change save id.")
    print("Make sure Ollama is running locally with your model loaded!\n")

    # Ensure backend is up and get base URL
    try:
        api_base = ensure_backend()
    except Exception as e:
        print(f"[error] {e}")
        print("Make sure you have installed dependencies and Ollama is running.")
        sys.exit(1)

    turn_url = f"{api_base}/turn"
    save_id = DEFAULT_SAVE_ID
    print(f"Using save_id: {save_id}")
    print("Connected to backend successfully!\n")

    # Ask for the first input BEFORE sending anything
    user_text = input("🎯 > ").strip() or "Start a new adventure in the undercity."

    with httpx.Client(timeout=120.0) as client:
        while True:
            # CLI commands
            if user_text.lower() in ("/quit", "/exit"):
                print("👋 Thanks for playing! Goodbye.")
                break
            if user_text.lower().startswith("/save"):
                parts = user_text.split(None, 1)
                if len(parts) == 2 and parts[1].strip():
                    save_id = parts[1].strip()
                    print(f"💾 Save slot changed to '{save_id}'")
                else:
                    print("Usage: /save <id>")
                user_text = input("🎯 > ").strip()
                continue

            # Send the turn to the API
            payload = {"player_input": user_text, "save_id": save_id}
            try:
                print("🤔 Thinking...")
                r = client.post(turn_url, json=payload)
                r.raise_for_status()
                data = r.json()
            except httpx.HTTPStatusError as e:
                print(f"[HTTP {e.response.status_code}] {e.response.text[:400]}")
                user_text = input("🎯 > ").strip()
                continue
            except Exception as e:
                print(f"[network error] {e}")
                user_text = input("🎯 > ").strip()
                continue

            prose = (data.get("prose") or "").strip()
            if prose:
                print("\n" + "="*50)
                print(prose)
                print("="*50)
            else:
                print("\n(no response from game master)")

            user_text = input("\n🎯 > ").strip()

if __name__ == "__main__":
    main()
