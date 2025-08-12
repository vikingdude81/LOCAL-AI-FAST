#!/usr/bin/env python3
"""
Simple Ollama Chat CLI
Chat with a local Ollama model directly from the terminal.
"""

import requests

def main():
    import datetime, time
    model = "mistral:7b"
    print(f"Ollama Chat CLI — Model: {model}")
    print("Type 'quit' or 'exit' to leave.")
    while True:
        prompt = input(f"[{datetime.datetime.now().strftime('%H:%M:%S')}] You: ").strip()
        if prompt.lower() in ("quit", "exit"):
            print("Goodbye!")
            break
        start = time.time()
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": model,
                "prompt": prompt,
                "options": {"num_predict": 128, "temperature": 0.7},
                "stream": False
            }
        )
        elapsed = time.time() - start
        data = response.json()
        print(f"[{datetime.datetime.now().strftime('%H:%M:%S')}] Ollama ({model}):", data.get("response", "[No response]"))
        print(f"Response time: {elapsed:.2f} seconds\n")

if __name__ == "__main__":
    main()
