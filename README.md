
# Local Text RPG with Ollama

A local text-based RPG that uses Ollama for AI-powered game mastering.

## Setup

### For Replit Development:
1. **Note**: Ollama cannot run directly in Replit. This setup is for local development only.

2. **Local Ollama Setup Required**:
   - Install Ollama locally
   - Pull your preferred model (e.g., `ollama pull llama3.2:3b`)
   - Start Ollama server locally

3. **Dependencies are already installed via pyproject.toml**

### For Local Development (after cloning from Git):
1. **Clone the repository**:
   ```bash
   git clone <your-repo-url>
   cd <your-repo-name>
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment**:
   - Copy `.env.example` to `.env` (or create `.env`)
   - Update `OLLAMA_MODEL` to match your installed model

4. **Run the game**:
   ```bash
   python main.py
   ```

## Running the Game

### Option 1: Auto-start (Recommended)
```bash
python main.py
```
This will launch the CLI client which automatically starts the FastAPI backend.

### Option 2: Manual start
Terminal 1 (Backend):
```bash
uvicorn app.main:app --reload --port 8010
```

Terminal 2 (CLI Client):
```bash
python cli.py
```

## Game Commands

- Type anything to interact with the game world
- `/save <id>` - Switch to a different save slot
- `/quit` - Exit the game

## Configuration

Edit `.env` to customize:
- `OLLAMA_URL` - Ollama server URL (default: http://localhost:11434/api/generate)
- `OLLAMA_MODEL` - Model name (e.g., llama3.2:3b, mistral:7b)
- `PORT` - Change backend port
- `MAX_TOKENS` - Limit response length
- `TEMPERATURE` - Control AI creativity (0.0-1.0)

## Architecture

- **FastAPI Backend** (`app/main.py`): Handles game state and Ollama communication
- **CLI Client** (`cli.py`): Interactive terminal interface
- **Main Entry** (`main.py`): Simple launcher script

The backend maintains game state in memory and sends prompts to Ollama for creative responses.
