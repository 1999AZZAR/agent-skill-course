#!/usr/bin/env python3
"""
Template script for agent skills.
Usage: python3 scripts/main.py <command> [args]

Replace this with your actual implementation.
"""
import sys
import os
import json
import argparse

# Environment variables (never hardcode secrets)
API_KEY = os.getenv("MY_API_KEY")

def main():
    parser = argparse.ArgumentParser(description="Skill Name")
    parser.add_argument("command", help="Command to execute")
    parser.add_argument("--output", choices=["json", "text"], default="json")
    args = parser.parse_args()

    if not API_KEY:
        print(json.dumps({"error": "MY_API_KEY environment variable not set"}))
        sys.exit(1)

    # Replace with your logic
    result = {"status": "ok", "command": args.command, "message": "Replace this with actual implementation"}

    if args.output == "json":
        print(json.dumps(result, indent=2))
    else:
        print(result.get("message", ""))

if __name__ == "__main__":
    main()
