#!/bin/bash

echo "🚀 Setting up Claude React Agent with Code Execution Tool"
echo "======================================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed. Please install Python 3 first."
    exit 1
fi

echo "✅ Python 3 found"

# Install requirements
echo "📦 Installing Python dependencies..."
if pip3 install -r requirements.txt; then
    echo "✅ Dependencies installed successfully"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi

# Make the script executable
chmod +x claude_react_agent.py

# Check for API key
if [ -z "$ANTHROPIC_API_KEY" ]; then
    echo ""
    echo "⚠️  ANTHROPIC_API_KEY environment variable not set"
    echo "   You can set it by running: export ANTHROPIC_API_KEY='your_api_key_here'"
    echo "   Or pass it directly using the --api-key parameter"
else
    echo "✅ ANTHROPIC_API_KEY found"
fi

echo ""
echo "🎉 Setup complete!"
echo ""
echo "Try running:"
echo "  python3 claude_react_agent.py --mode generate --input 'Create a hello world function'"
echo "  python3 claude_react_agent.py --mode execute --input 'Calculate factorial of 5'"
echo ""
echo "For more examples, see README.md"
