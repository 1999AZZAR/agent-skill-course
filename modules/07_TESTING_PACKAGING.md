# Modul 7: Testing, Validasi & Packaging

## Testing Script

### Manual Testing
Sebelum packaging, pastikan setiap script berjalan tanpa error:
```bash
# Test dengan argument valid
python3 scripts/my_script.py "test query"

# Test tanpa argument (harus menampilkan usage)
python3 scripts/my_script.py

# Test dengan input edge case
python3 scripts/my_script.py ""
python3 scripts/my_script.py "query with special chars !@#$"
```

### Checklist Testing
- [ ] Script berjalan tanpa error dengan input normal.
- [ ] Script menampilkan pesan error yang jelas untuk input invalid.
- [ ] Output dalam format JSON yang valid.
- [ ] Environment variables terdokumentasi dan dicek di awal script.
- [ ] Timeout pada semua network calls.

## Validasi Skill

Gunakan validator bawaan untuk memastikan skill memenuhi standar:
```bash
python3 /path/to/skill-creator/scripts/quick_validate.py path/to/my-skill/
```

### Yang Dicek Validator
1. **Frontmatter**: Format YAML valid, field `name` dan `description` ada.
2. **Naming**: Nama skill sesuai konvensi (lowercase, hyphen-case).
3. **Structure**: Direktori terorganisir dengan benar.
4. **Description**: Cukup deskriptif untuk triggering.
5. **References**: Semua file yang direferensikan ada.

## Packaging

Setelah validasi lolos, package skill menjadi file `.skill`:
```bash
python3 /path/to/skill-creator/scripts/package_skill.py path/to/my-skill/
```

Output: `my-skill.skill` (format ZIP dengan ekstensi `.skill`).

### Catatan Packaging
- Symlink akan ditolak (packaging gagal).
- File `.git/` otomatis di-exclude.
- File `.env` sebaiknya di-gitignore (jangan ikut di-package).

## Iterasi
Setelah skill dipakai:
1. Perhatikan di mana agent **kesulitan** atau **salah langkah**.
2. Identifikasi instruksi yang perlu diperjelas.
3. Update SKILL.md atau tambah reference.
4. Re-package dan test lagi.
