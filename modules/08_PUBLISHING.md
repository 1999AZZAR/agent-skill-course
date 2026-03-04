# Modul 8: Publishing ke ClawHub

## Apa itu ClawHub?
ClawHub (clawhub.com) adalah registry publik untuk skill OpenClaw. Tempat developer menerbitkan skill agar bisa diinstal oleh pengguna lain.

## Proses Publishing

### 1. Pastikan Skill Sudah Valid
```bash
python3 scripts/quick_validate.py path/to/my-skill/
```

### 2. Package Skill
```bash
python3 scripts/package_skill.py path/to/my-skill/
```

### 3. Publish via ClawHub CLI
```bash
# Login (sekali)
clawhub login

# Publish
clawhub publish my-skill.skill

# Update versi yang sudah ada
clawhub publish my-skill.skill --version 1.2.0
```

### 4. Install Skill (Sisi User)
```bash
clawhub install my-skill
clawhub update my-skill
```

## Best Practices untuk Publishing
1. **Deskripsi yang jelas**: User (dan agent) harus langsung paham fungsi skill dari deskripsi.
2. **Minimal dependencies**: Semakin sedikit dependency, semakin mudah diinstal.
3. **Dokumentasi environment**: Jelaskan semua env var yang dibutuhkan di SKILL.md.
4. **Versioning**: Gunakan semantic versioning (major.minor.patch).
5. **Jangan sertakan secrets**: Pastikan `.env` ada di `.gitignore`.
