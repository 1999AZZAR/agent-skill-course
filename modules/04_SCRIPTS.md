# Modul 4: Menulis Script yang Efektif

Script adalah "tangan" dari skill. Mereka memberikan kemampuan eksekusi deterministik yang tidak bisa dicapai hanya dengan instruksi teks.

## Kapan Membuat Script?
- Kode yang sama ditulis ulang **lebih dari 2 kali**.
- Butuh hasil yang **konsisten dan deterministik**.
- Operasi yang **rawan error** jika ditulis manual setiap kali.
- Integrasi dengan **API eksternal** yang butuh autentikasi.

## Bahasa yang Direkomendasikan
| Bahasa | Kapan Pakai |
| :--- | :--- |
| **Python** | Default choice. API calls, data processing, file manipulation. |
| **Bash** | System commands, quick automation, file operations. |
| **Node.js** | Web scraping, real-time tools, npm ecosystem. |

## Anatomi Script yang Baik

```python
#!/usr/bin/env python3
"""
Short description of what this script does.
Usage: python3 scripts/my_script.py <arg1> <arg2>
"""
import sys
import os
import json

def main():
    # 1. Parse arguments
    if len(sys.argv) < 2:
        print(json.dumps({"error": "Usage: my_script.py <query>"}))
        sys.exit(1)

    query = sys.argv[1]

    # 2. Do the work
    result = process(query)

    # 3. Output as JSON (agent-friendly)
    print(json.dumps(result, indent=2))

def process(query):
    # Core logic here
    return {"status": "ok", "data": query}

if __name__ == "__main__":
    main()
```

## Prinsip Desain Script

### 1. Output Selalu JSON
Agent membaca output. JSON adalah format paling mudah diparsing.
```python
# Bagus
print(json.dumps({"status": "ok", "count": 42}))

# Buruk
print("Status: ok, Count: 42")
```

### 2. Error Handling yang Jelas
```python
try:
    result = api_call()
except Exception as e:
    print(json.dumps({"error": str(e)}))
    sys.exit(1)
```

### 3. Environment Variables untuk Secrets
```python
API_KEY = os.getenv("MY_API_KEY")
if not API_KEY:
    print(json.dumps({"error": "MY_API_KEY not set"}))
    sys.exit(1)
```

### 4. Timeout pada Network Calls
```python
response = requests.get(url, timeout=10)
```

### 5. Argparse untuk CLI yang Kompleks
```python
import argparse
parser = argparse.ArgumentParser(description="My Tool")
parser.add_argument("command", choices=["search", "list", "delete"])
parser.add_argument("query", nargs="?", default="")
args = parser.parse_args()
```

## Anti-Pattern Script
- ❌ Hardcode API keys di dalam script.
- ❌ Output yang tidak terstruktur (plain text campur-campur).
- ❌ Tidak ada error handling (script crash tanpa pesan).
- ❌ Dependency yang tidak didokumentasikan.
- ❌ Script yang terlalu besar (>300 baris). Pecah jadi modul.
