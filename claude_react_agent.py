#!/usr/bin/env python3
"""
Claude React Agent with Code Execution Tool (Claude 4 Sonnet)
"""

import argparse
import logging
import anthropic
from typing import Dict, Any, List
import os

# -----------------------------------------------------------
# Logging setup
# -----------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


# -----------------------------------------------------------
# Code Execution Tool Class
# -----------------------------------------------------------
class CodeExecutionTool:
    """Executes code using Claude's built-in code execution sandbox."""

    def __init__(self, api_key: str):
        self.client = anthropic.Anthropic(
            api_key=api_key,
            # Add required headers
            default_headers={
                "anthropic-version": "2023-06-01",
                "anthropic-beta": "code-execution-2025-08-25,files-api-2025-04-14"
            }
        )
        self.model = "claude-sonnet-4-5"
        logger.info("Initialized Claude Code Execution Tool")

    def extract_file_ids(self, response) -> List[str]:
        """Extract file IDs from code execution response."""
        file_ids = []
        for item in response.content:
            if item.type == 'bash_code_execution_tool_result':
                content_item = item.content
                if content_item.type == 'bash_code_execution_result':
                    for file in content_item.content:
                        if hasattr(file, 'file_id'):
                            file_ids.append(file.file_id)
        return file_ids
        
    def download_files(self, file_ids: List[str]) -> List[Dict[str, str]]:
        """Download files using their file IDs."""
        downloaded_files = []
        for file_id in file_ids:
            try:
                file_metadata = self.client.beta.files.retrieve_metadata(file_id)
                file_content = self.client.beta.files.download(file_id)
                
                file_content.write_to_file(file_metadata.filename)
                logger.info(f"Downloaded: {file_metadata.filename}")
                
                downloaded_files.append({
                    "filename": file_metadata.filename,
                    "file_id": file_id
                })
            except Exception as e:
                logger.error(f"Error downloading file {file_id}: {e}")
        
        return downloaded_files

    def process_query(self, query: str) -> Dict[str, Any]:
        """Let Claude handle reasoning + execution automatically."""
        try:
            logger.info("Processing query using Claude Code Execution Tool...")

            response = self.client.beta.messages.create(
                model=self.model,
                max_tokens=2000,
                betas=["code-execution-2025-08-25", "files-api-2025-04-14"],
                tools=[{
                    "type": "code_execution_20250825",
                    "name": "code_execution"
                }],
                messages=[
                    {
                        "role": "user",
                        "content": f"You can write and run code to answer this:\n\n{query}"
                    }
                ],
            )

            result_text = ""
            tool_uses = []
            
            if hasattr(response, "content"):
                for c in response.content:
                    if c.type == "text":
                        result_text += c.text
                    elif c.type == "tool_use":
                        tool_uses.append({
                            "name": c.name,
                            "input": c.input
                        })
            
            # Extract and download any files created during code execution
            file_ids = self.extract_file_ids(response)
            downloaded_files = self.download_files(file_ids)

            return {
                "success": True, 
                "query": query, 
                "response": result_text.strip(),
                "tool_uses": tool_uses,
                "downloaded_files": downloaded_files
            }

        except Exception as e:
            logger.error(f"Error processing query: {e}")
            return {"success": False, "error": str(e), "query": query}


# -----------------------------------------------------------
# Claude React Agent
# -----------------------------------------------------------
class ClaudeReactAgent:
    """Simple ReAct-style agent that can generate and/or execute code."""

    def __init__(self, api_key: str):
        self.client = anthropic.Anthropic(
            api_key=api_key,
            default_headers={
                "anthropic-version": "2023-06-01",
                "anthropic-beta": "code-execution-2025-08-25,files-api-2025-04-14"
            }
        )
        self.model = "claude-sonnet-4-5"
        self.executor = CodeExecutionTool(api_key)
        logger.info("Claude React Agent initialized successfully")


    def run(self, user_input: str) -> Dict[str, Any]:
        """Run the agent."""
        return self.executor.process_query(user_input)


# -----------------------------------------------------------
# CLI Entrypoint
# -----------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(description="Claude React Agent with Code Execution Tool")
    parser.add_argument("--input", type=str, required=True, help="Prompt or code input")
    parser.add_argument("--api_key", type=str, required=False, help="Anthropic API key")
    args = parser.parse_args()

    api_key = os.getenv("ANTHROPIC_API_KEY")
    agent = ClaudeReactAgent(api_key)

    output = agent.run(args.input)

    print("\n" + "=" * 60)
    print(f"CLAUDE REACT AGENT - MODE: direct")
    print("=" * 60)
    print(f"\n📝 USER INPUT:\n{args.input}\n")
    if "code" in output:
        print("🔧 GENERATED CODE:\n----------------------------------------")
        print(output["code"])
        print("\n----------------------------------------\n")
    print("Output: ", output)
    if "result" in output:
        print("✅ EXECUTION RESULT:\n")
        print(output["result"])
    if "downloaded_files" in output and output["downloaded_files"]:
        print("\n📁 DOWNLOADED FILES:")
        for file in output["downloaded_files"]:
            print(f"  - {file['filename']} (ID: {file['file_id']})")
    print("=" * 60)


if __name__ == "__main__":
    main()
