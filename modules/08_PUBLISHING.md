# Modul 8: Publishing & Distribusi

Setelah skill selesai dibuat, ada beberapa cara untuk mendistribusikannya.

## Opsi 1: GitHub Repository (Paling Fleksibel)

Cara paling universal. Skill di-push ke GitHub repo, lalu bisa diinstal oleh siapa saja.

### Publish
```bash
cd my-skill/
git init
git add .
git commit -m "feat: initial skill release"
gh repo create my-skill --public --source=. --push
```

### Install (via skills.sh CLI)
```bash
# Install dari GitHub repo
npx skills add username/my-skill

# Install dari URL langsung
npx skills add https://github.com/username/my-skill
```

Skills CLI dari Vercel (`skills.sh`) secara otomatis mendeteksi `SKILL.md` di repo dan menginstalnya ke agent yang sedang aktif (Cursor, Claude Code, Codex, Gemini CLI, dll).

### Keuntungan GitHub
- Versioning bawaan (tags/releases).
- Issues & PR untuk kolaborasi.
- Bisa diinstal langsung tanpa registry tambahan.
- Mendukung 20+ coding agent via `npx skills add`.

## Opsi 2: skills.sh Registry

[skills.sh](https://skills.sh) adalah directory dan leaderboard untuk skill packages yang dikelola oleh Vercel.

### Fitur
- Pencarian skill berdasarkan kategori dan popularitas.
- Statistik penggunaan dan instalasi.
- Leaderboard skill terpopuler.

### Cara Masuk ke Registry
Pastikan repo GitHub kamu memiliki `SKILL.md` yang valid di root folder. Skills yang dipublish ke GitHub secara otomatis bisa ditemukan di skills.sh.

## Opsi 3: ClawHub (Khusus OpenClaw)

[ClawHub](https://clawhub.com) adalah registry khusus untuk ekosistem OpenClaw.

### Publish
```bash
# Login (sekali)
clawhub login

# Package dulu
python3 scripts/package_skill.py path/to/my-skill/

# Publish
clawhub publish my-skill.skill --version 1.0.0
```

### Install
```bash
clawhub install my-skill
clawhub update my-skill
```

## Opsi 4: Well-Known Path (Untuk Dokumentasi Website)

Jika kamu punya website dokumentasi, skill bisa diserve di path standar:
```
https://example.com/.well-known/skills/default/skill.md
```

Agent akan otomatis menemukan skill saat user menjalankan:
```bash
npx skills add https://example.com
```

Platform seperti Mintlify secara otomatis meng-generate file ini dari dokumentasi yang ada.

## Perbandingan Opsi

| Metode | Target Audience | Instalasi | Versioning |
| :--- | :--- | :--- | :--- |
| **GitHub** | Semua agent | `npx skills add user/repo` | Git tags |
| **skills.sh** | Semua agent | `npx skills add package` | Otomatis |
| **ClawHub** | OpenClaw only | `clawhub install name` | Semantic |
| **Well-Known** | Website/docs | `npx skills add URL` | Selalu latest |

## Best Practices
1. **Selalu mulai dari GitHub** — paling fleksibel dan universal.
2. **Tag release** — gunakan `git tag v1.0.0` untuk versioning yang jelas.
3. **Deskripsi repo** — tulis deskripsi yang jelas di GitHub agar mudah ditemukan.
4. **Jangan sertakan `.env`** — pastikan ada `.gitignore` yang mencakup file secrets.
5. **Test sebelum publish** — validasi skill sebelum push ke publik.
