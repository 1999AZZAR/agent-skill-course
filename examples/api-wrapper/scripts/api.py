#!/usr/bin/env python3
"""API Wrapper example. Usage: api.py <command> [args]"""
import sys
import os
import json
import ssl
import urllib.request
import argparse

BASE_URL = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com")

def api_get(endpoint):
    url = f"{BASE_URL}{endpoint}"
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "OpenClaw-Skill/1.0"})
        with urllib.request.urlopen(req, timeout=10, context=ctx) as resp:
            return json.loads(resp.read().decode())
    except Exception as e:
        return {"error": str(e)}

def list_posts(limit=10):
    data = api_get(f"/posts?_limit={limit}")
    if isinstance(data, list):
        return [{"id": p["id"], "title": p["title"]} for p in data]
    return data

def get_post(post_id):
    return api_get(f"/posts/{post_id}")

def search_posts(query):
    data = api_get("/posts")
    if isinstance(data, list):
        return [{"id": p["id"], "title": p["title"]}
                for p in data if query.lower() in p["title"].lower()]
    return data

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="API Wrapper")
    parser.add_argument("command", choices=["list", "get", "search"])
    parser.add_argument("arg", nargs="?", default="")
    parser.add_argument("--limit", type=int, default=10)
    args = parser.parse_args()

    if args.command == "list":
        result = list_posts(args.limit)
    elif args.command == "get":
        result = get_post(args.arg)
    elif args.command == "search":
        result = search_posts(args.arg)

    print(json.dumps(result, indent=2))
