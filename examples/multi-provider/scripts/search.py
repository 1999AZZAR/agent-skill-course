#!/usr/bin/env python3
"""Multi-provider search aggregator. Usage: search.py <source> <query>"""
import sys
import json
import ssl
import urllib.request
import urllib.parse
import argparse
import concurrent.futures
import xml.etree.ElementTree as ET

CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE
UA = "Mozilla/5.0 (compatible; OpenClaw-Skill/1.0)"

def wiki_search(query):
    url = f"https://en.wikipedia.org/w/api.php?action=opensearch&search={urllib.parse.quote(query)}&limit=5&format=json"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=10, context=CTX) as resp:
            data = json.loads(resp.read().decode())
            if isinstance(data, list) and len(data) > 3:
                return [{"source": "wiki", "title": data[1][i], "link": data[3][i],
                         "snippet": data[2][i]} for i in range(len(data[1]))]
    except Exception as e:
        return [{"source": "wiki", "error": str(e)}]
    return []

def news_search(query):
    url = f"https://news.google.com/rss/search?q={urllib.parse.quote(query)}&hl=en&gl=US"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=10, context=CTX) as resp:
            root = ET.fromstring(resp.read())
            return [{"source": "news", "title": item.find("title").text,
                     "link": item.find("link").text}
                    for item in root.findall(".//item")[:5]]
    except Exception as e:
        return [{"source": "news", "error": str(e)}]

def search_all(query):
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
        futures = {ex.submit(wiki_search, query): "wiki",
                   ex.submit(news_search, query): "news"}
        for f in concurrent.futures.as_completed(futures):
            try:
                res = f.result()
                if res:
                    results.extend(res)
            except Exception:
                pass
    return results

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Multi-Provider Search")
    parser.add_argument("source", choices=["wiki", "news", "all"])
    parser.add_argument("query")
    args = parser.parse_args()

    if args.source == "all":
        res = search_all(args.query)
    elif args.source == "wiki":
        res = wiki_search(args.query)
    else:
        res = news_search(args.query)

    print(json.dumps(res, indent=2))
