# Claude React Agent with Code Execution Tool

A Python CLI tool for sending natural language or code-related prompts to Anthropic's Claude API with trusted code execution and result retrieval, including file downloads.

## Features
- **Direct Execution:** Submits a query or task, returns execution response, logs, and any generated files.
- **Claude Sonnet 4 Code Sandbox:** Runs securely in Claude's latest code execution environment.
- **CLI Interface:** Simple Python CLI for interactive or scripted use.
- **File Downloading:** Automatically downloads files created during code execution.
- **Robust Logging:** Shows execution context, tool uses, and full outputs.

## Installation

1. **Clone this repository or download the scripts**

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your Anthropic API key:**
   ```bash
   export ANTHROPIC_API_KEY="your_api_key_here"
   ```

## Usage

Run the CLI with your question, task, or code prompt:

```bash
python3 claude_react_agent.py --input "Calculate the average of numbers 1 through 100"
```

- `--input` (required): The prompt/query for Claude. Can be anything Claude understands, from coding instructions to data science requests.

**API Key:**
- The `ANTHROPIC_API_KEY` environment variable must be set before running; passing via CLI is not supported in this version.

## Example Outputs
On successful execution, the CLI prints:
- Logs and context
- Execution output/result
- Downloaded file(s) (if any)

### Sample
```bash
$ python3 claude_react_agent.py --input "Write a function to sum a list of integers and save the code as sum_func.py"
============================================================
CLAUDE REACT AGENT - MODE: direct
============================================================

📝 USER INPUT:
Write a function to sum a list of integers and save the code as sum_func.py

Output:  {'success': True, 'query': '...', 'response': '...', 'tool_uses': [...], 'downloaded_files': [{'filename': 'sum_func.py', 'file_id': '...'}]}

📁 DOWNLOADED FILES:
  - sum_func.py (ID: ...)
============================================================
```

## File Downloading
When code execution creates files, the CLI downloads these to the current directory, reporting file names and IDs.

## Helper Scripts

### Setup
```bash
./setup.sh
```
Installs dependencies and provides API key setup instructions.

### Test Examples
Run:
```bash
./test_examples.sh
```
This runs several example tasks to quickly verify tool functionality.

## Troubleshooting
- If you see `API key is required`, ensure you have `export ANTHROPIC_API_KEY='...'` in your shell.
- Ensure all dependencies in requirements.txt are installed.
- For execution or import errors, verify your Python is >=3.8.
