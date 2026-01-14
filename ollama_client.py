#!/usr/bin/env python3
"""
Simple Ollama Client for llama3.2:1b
"""

import requests
import json

print("Using llama3.2:1b - Type 'quit' to exit\n")

while True:
    user_input = input("You: ")
    if user_input.lower() in ['quit', 'exit', 'stop']:
        print("Ollama: Goodbye!")
        break
    
    endpoint = "http://localhost:11434/api/generate"
    payload = {
        "model": "llama3.2:1b",
        "prompt": user_input,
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
        print(f"Ollama: {result.get('response', 'No response received')}\n")
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}\n")
    except json.JSONDecodeError:
        print("Error: Invalid response from Ollama\n")