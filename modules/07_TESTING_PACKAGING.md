# Modul 7: Testing & Validasi

## Testing Script

### Manual Testing
Sebelum didistribusikan, pastikan setiap script di dalam folder `scripts/` berjalan tanpa error:
```bash
# Test dengan argument valid
python3 scripts/my_script.py "test query"

# Test tanpa argument (harus menampilkan usage/help)
python3 scripts/my_script.py --help

# Test dengan input edge case
python3 scripts/my_script.py ""
python3 scripts/my_script.py "query with special chars !@#$"
```

### Checklist Testing
- [ ] Script berjalan tanpa error dengan input normal.
- [ ] Script menampilkan pesan error yang jelas untuk input invalid.
- [ ] Output dalam format JSON yang valid (Agent-friendly).
- [ ] Environment variables terdokumentasi dan dicek di awal script.
- [ ] Timeout pada semua network calls agar agent tidak "hang".

## Validasi SKILL.md

Karena `SKILL.md` adalah file utama yang dibaca agent, pastikan:
1. **Trigger Check**: Apakah deskripsi di frontmatter benar-benar memicu agent saat kamu memberikan perintah relevan?
2. **Path Check**: Apakah semua link ke file di `references/` atau `scripts/` benar dan bisa dibuka?
3. **Token Efficiency**: Hapus kata-kata basa-basi. Langsung ke instruksi teknis.

## Packaging (Opsional & Platform Specific)

Untuk ekosistem global (GitHub/Vercel), kamu tidak perlu melakukan packaging. Cukup push folder skill ke GitHub.

Namun, untuk platform tertentu seperti **OpenClaw**, ada proses pemaketan menjadi file `.skill`:
```bash
# Validasi standar OpenClaw
python3 /path/to/skill-creator/scripts/quick_validate.py path/to/my-skill/

# Packaging menjadi file binary .skill
python3 /path/to/skill-creator/scripts/package_skill.py path/to/my-skill/
```

### Catatan Penting
- **Symlinks**: Hindari penggunaan symlink karena sering ditolak saat packaging atau instalasi lintas OS.
- **Git Ignore**: Jangan sertakan folder `.git/` atau file `.env` yang berisi rahasia dalam distribusi publik.

## Iterasi: "The Feedback Loop"
Setelah skill terpasang:
1. Jalankan tugas nyata menggunakan skill tersebut.
2. Perhatikan di mana agent **bingung**, **salah memilih script**, atau **gagal memahami parameter**.
3. Perbaiki instruksi di SKILL.md.
4. Ulangi sampai agent bisa menjalankan tugas secara mandiri tanpa bantuan manual.
