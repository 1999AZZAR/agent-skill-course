# Modul 2: Anatomi Skill (Struktur File)

## Struktur Minimum
Sebuah skill hanya butuh **satu file**: `SKILL.md`.
```
my-skill/
└── SKILL.md        ← Wajib ada
```

## Struktur Lengkap (Production-Ready)
```
my-skill/
├── SKILL.md              ← Instruksi utama (wajib)
├── scripts/              ← Kode executable (opsional)
│   ├── main.py
│   └── helper.sh
├── references/           ← Dokumentasi pendukung (opsional)
│   ├── api-docs.md
│   └── schema.md
└── assets/               ← File untuk output (opsional)
    ├── template.html
    └── logo.png
```

## Penjelasan Tiap Komponen

### `SKILL.md` (Wajib)
File utama yang dibaca oleh AI agent. Berisi:
- **YAML Frontmatter**: Metadata (`name`, `description`) untuk triggering.
- **Markdown Body**: Instruksi langkah-langkah penggunaan skill.

### `scripts/` (Opsional)
Kode yang bisa dieksekusi langsung oleh agent.
- **Kapan pakai**: Ketika kode yang sama ditulis ulang berulang kali, atau butuh hasil deterministik.
- **Contoh**: `scripts/generate.py` untuk image generation, `scripts/query_db.py` untuk database query.
- **Keuntungan**: Hemat token (tidak perlu generate ulang), hasilnya konsisten.

### `references/` (Opsional)
Dokumentasi yang dimuat ke context **hanya saat dibutuhkan**.
- **Kapan pakai**: Untuk informasi detail yang terlalu panjang untuk SKILL.md.
- **Contoh**: `references/db-schema.md`, `references/api-endpoints.md`.
- **Keuntungan**: Menjaga SKILL.md tetap ringkas.

### `assets/` (Opsional)
File yang digunakan dalam output, **bukan** untuk dibaca ke context.
- **Kapan pakai**: Template, gambar, font, boilerplate code.
- **Contoh**: `assets/email-template.html`, `assets/logo.png`.

## Aturan Penamaan
- Gunakan **lowercase**, **huruf**, **angka**, dan **hyphen** saja.
- Maksimal 64 karakter.
- Nama folder = nama skill.
- Contoh: `search-cluster`, `wp-auto-poster`, `pihole-ctl`.

## File yang TIDAK Boleh Ada
Jangan tambahkan file yang tidak relevan untuk agent:
- ❌ `README.md` (gunakan SKILL.md)
- ❌ `CHANGELOG.md`
- ❌ `INSTALLATION_GUIDE.md`
- ❌ `LICENSE` (kecuali memang diperlukan)

Skill dibuat untuk AI agent, bukan untuk manusia membaca di GitHub. Setiap file tambahan = token tambahan yang terbuang.
