# Modul 5: References & Assets (Progressive Disclosure)

## Prinsip Utama: Hemat Context Window
Context window adalah resource terbatas yang dibagi antara system prompt, conversation history, skill metadata, dan request user. Skill yang bagus memuat informasi **secara bertahap**, bukan sekaligus.

## Tiga Level Loading
```
Level 1: Metadata (name + description)     → Selalu dimuat (~100 kata)
Level 2: SKILL.md body                     → Dimuat saat skill trigger (<5k kata)
Level 3: references/ & assets/             → Dimuat on-demand (unlimited)
```

## References (`references/`)

### Kapan Pakai
- Dokumentasi API yang detail (endpoint, parameter, response).
- Skema database (tabel, relasi, tipe data).
- Domain knowledge yang spesifik (kebijakan perusahaan, SOP).
- Panduan workflow yang panjang.

### Cara Referensi dari SKILL.md
```markdown
## Database Queries
For table schemas and relationships, see [references/db-schema.md](references/db-schema.md).

## API Endpoints
For full API documentation, see [references/api-docs.md](references/api-docs.md).
```

### Organisasi untuk Multi-Domain
```
my-skill/
├── SKILL.md
└── references/
    ├── finance.md      ← Dimuat saat user tanya soal keuangan
    ├── sales.md        ← Dimuat saat user tanya soal penjualan
    └── product.md      ← Dimuat saat user tanya soal produk
```

### Tips untuk File Besar
Jika reference file > 100 baris, tambahkan Table of Contents di awal:
```markdown
# API Reference
## Table of Contents
1. Authentication
2. Users Endpoint
3. Orders Endpoint
4. Webhooks
...
```

## Assets (`assets/`)

### Kapan Pakai
- Template HTML/email yang akan di-copy.
- Gambar logo/icon untuk branding.
- Boilerplate project (starter code).
- Font files.

### Perbedaan dengan References
| Aspek | References | Assets |
| :--- | :--- | :--- |
| Tujuan | Dibaca ke context | Dipakai di output |
| Dimuat? | Ya (ke context window) | Tidak (di-copy/move) |
| Contoh | `api-docs.md` | `template.html` |

## Anti-Pattern
- ❌ Menaruh SEMUA informasi di SKILL.md (bloat).
- ❌ Nested references (reference merujuk ke reference lain). Maksimal 1 level deep.
- ❌ Duplikasi informasi antara SKILL.md dan references.
- ❌ Reference file tanpa link dari SKILL.md (orphan file).
