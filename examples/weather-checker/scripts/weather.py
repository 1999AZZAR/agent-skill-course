#!/usr/bin/env python3
"""Fetch weather data from wttr.in. Usage: weather.py <location> [--format short]"""
import sys
import json
import ssl
import urllib.request
import argparse

def fetch_weather(location, short=False):
    url = f"https://wttr.in/{location}?format=j1"
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "curl/7.68.0"})
        with urllib.request.urlopen(req, timeout=10, context=ctx) as resp:
            data = json.loads(resp.read().decode())
            current = data["current_condition"][0]
            result = {
                "location": location,
                "temperature_c": current["temp_C"],
                "condition": current["weatherDesc"][0]["value"],
                "humidity": current["humidity"],
                "wind_kmph": current["windspeedKmph"]
            }
            if not short:
                result["forecast"] = [
                    {
                        "date": day["date"],
                        "max_c": day["maxtempC"],
                        "min_c": day["mintempC"],
                        "condition": day["hourly"][4]["weatherDesc"][0]["value"]
                    }
                    for day in data.get("weather", [])[:3]
                ]
            return result
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Weather Checker")
    parser.add_argument("location", help="City or location name")
    parser.add_argument("--format", choices=["full", "short"], default="full")
    args = parser.parse_args()
    result = fetch_weather(args.location, short=(args.format == "short"))
    print(json.dumps(result, indent=2))
