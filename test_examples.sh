#!/bin/bash

echo "🧪 Testing Claude React Agent Examples"
echo "====================================="

# Check if API key is set
if [ -z "$ANTHROPIC_API_KEY" ]; then
    echo "❌ ANTHROPIC_API_KEY not set. Please set it first:"
    echo "   export ANTHROPIC_API_KEY='your_api_key_here'"
    exit 1
fi

echo "✅ API key found"
echo ""

# Test 1: Generate Mode - Simple function
echo "🔧 Test 1: Generate Mode - Creating a factorial function"
echo "Command: python3 claude_react_agent.py --mode generate --input 'Create a function to calculate factorial of a number'"
echo ""
python3 claude_react_agent.py --mode generate --input "Create a function to calculate factorial of a number"

echo ""
echo "Press Enter to continue to next test..."
read

# Test 2: Execute Mode - Mathematical calculation
echo "🔧 Test 2: Execute Mode - Mathematical calculation"
echo "Command: python3 claude_react_agent.py --mode execute --input 'Calculate the sum of first 10 prime numbers'"
echo ""
python3 claude_react_agent.py --mode execute --input "Calculate the sum of first 10 prime numbers"

echo ""
echo "Press Enter to continue to next test..."
read

# Test 3: JSON Output
echo "🔧 Test 3: JSON Output Format"
echo "Command: python3 claude_react_agent.py --mode generate --input 'Create a simple sorting function' --output-format json"
echo ""
python3 claude_react_agent.py --mode generate --input "Create a simple sorting function" --output-format json

echo ""
echo "🎉 All tests completed!"
echo ""
echo "Try your own examples:"
echo "  python3 claude_react_agent.py --mode generate --input 'your task here'"
echo "  python3 claude_react_agent.py --mode execute --input 'your query here'"
