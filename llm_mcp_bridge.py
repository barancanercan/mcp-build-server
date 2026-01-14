#!/usr/bin/env python3
"""
Simple bridge between Ollama LLM and MCP server
"""

import requests
import json
import asyncio
from fastmcp import Client

def ask_ollama(prompt):
    """Ask Ollama model (llama3.2:1b) a question"""
    endpoint = "http://localhost:11434/api/generate"
    payload = {
        "model": "llama3.2:1b",
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.7,
            "num_predict": 200
        }
    }
    
    try:
        response = requests.post(endpoint, json=payload)
        response.raise_for_status()
        result = response.json()
        return result.get("response", "No response received")
    except requests.exceptions.RequestException as e:
        return f"Error: {e}"
    except json.JSONDecodeError:
        return "Error: Invalid response from Ollama"

async def ask_mcp_server(params):
    """Call MCP server search tool"""
    client = Client("server.py")
    async with client:
        result = await client.call_tool("search", params)
        return result

print("LLM-MCP Bridge - Ask questions to LLM or use MCP search")
print("Commands: 'search <query>' to use MCP search tool, anything else goes to LLM")
print("Type 'quit' to exit\n")

while True:
    user_input = input("You: ")
    if user_input.lower() in ['quit', 'exit', 'stop']:
        print("Goodbye!")
        break
    
    if user_input.lower().startswith('search '):
        query = user_input[7:]
        print("Searching via MCP server...")
        try:
            result = asyncio.run(ask_mcp_server({"query": query}))
            print(f"MCP Search Result: {result}\n")
        except Exception as e:
            print(f"Error calling MCP server: {e}\n")
    else:
        response = ask_ollama(user_input)
        print(f"LLM Response: {response}\n")