# Using tools

## Requirements

- Install [Ollama](https://ollama.com/)

- Download qwen3:4b model
  - `ollama pull qwen3:4b`
- Install Embedding model
  - `ollama pull nomic-embed-text`
- Install [Python](https://www.python.org/downloads/)

- Create Python virtual environment
  - Mac/Linux
    - `uv venv`
  - Windows
    - `uv venv`

- Activate virtual environment
  - Mac/Linux
    - `source .venv/bin/activate`
  - Windows
    - `.venv\Scripts\activate`

- Install `python-dotenv`
  - `uv pip install python-dotenv`

- Install OpenAI SDK
  - `uv pip install openai`
- Install Numpy
  - `uv pip install numpy`

- Add .env file
  ```
  BASE_URL=http://localhost:11434/v1
  API_KEY=ollama
  MODEL=qwen3:4b
  ```

## Running the app

- `python3 agent_tools.py`

## Prompting

- To ask questions for notes.txt use:
  - `summarize notes.txt` or `explain notes.txt`
- To ask questions for project.txt
  - `ask project.txt` + `question`

## Exit virtual environment

- `deactivate`
