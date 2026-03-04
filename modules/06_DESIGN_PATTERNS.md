# Modul 6: Design Patterns & Anti-Patterns

## Pattern 1: Single-Script Skill
Paling sederhana. Satu script utama yang melakukan satu tugas.
```
pihole-ctl/
├── SKILL.md
├── scripts/query_db.py
└── references/db-schema.md
```
**Cocok untuk**: Tools CLI wrapper, single API integration.

## Pattern 2: Multi-Provider Skill
Satu skill yang mendukung banyak provider/backend.
```
search-cluster/
├── SKILL.md
├── search-cluster.py          ← Orchestrator
├── stealth_fetch.py           ← Provider: Scrapling
└── references/search-apis.md  ← Dokumentasi semua provider
```
**Cocok untuk**: Aggregator, fallback systems, multi-engine tools.

## Pattern 3: Skill dengan Environment Config
Skill yang butuh konfigurasi per-instalasi.
```
mema-mailer/
├── SKILL.md
├── .env                       ← Konfigurasi lokal (gitignore!)
├── scripts/mailer.py
└── references/delivery-policy.md
```
**Cocok untuk**: API integrations, service connectors.

## Pattern 4: Hardware/Device Control Skill
Skill yang berinteraksi dengan perangkat fisik.
```
lappy-control/
├── SKILL.md
├── scripts/lappy              ← Executable wrapper
└── references/node-id.md      ← Device identifiers
```
**Cocok untuk**: IoT, remote device management, node control.

## Pattern 5: Skill dengan Asset Templates
Skill yang menghasilkan output dari template.
```
mema-mailer/
├── SKILL.md
├── scripts/mailer.py
├── assets/
│   └── professional.html      ← Email template
└── references/delivery-policy.md
```
**Cocok untuk**: Document generation, email builders, report generators.

---

## Anti-Patterns (Jangan Lakukan Ini)

### 1. The Kitchen Sink
Memasukkan terlalu banyak fitur dalam satu skill.
```
# BURUK: Skill yang terlalu luas
---
name: do-everything
description: Handles email, search, image generation, database queries, and deployment.
---
```
**Fix**: Pecah jadi skill terpisah per domain.

### 2. The Novel
SKILL.md yang terlalu panjang (>500 baris) dengan penjelasan bertele-tele.

**Fix**: Pindahkan detail ke `references/`, simpan hanya instruksi inti di SKILL.md.

### 3. The Orphan Script
Script yang ada di folder tapi tidak direferensikan di SKILL.md.

**Fix**: Setiap file harus disebutkan di SKILL.md dengan penjelasan kapan dipakai.

### 4. The Hardcoder
API keys, passwords, atau secrets yang di-hardcode di script.
```python
# BURUK
API_KEY = "sk-abc123..."

# BAGUS
API_KEY = os.getenv("MY_API_KEY")
```

### 5. The Silent Failure
Script yang gagal tanpa pesan error yang jelas.
```python
# BURUK
except: pass

# BAGUS
except Exception as e:
    print(json.dumps({"error": str(e)}))
    sys.exit(1)
```
