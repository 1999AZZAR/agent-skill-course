# Modul 3: SKILL.md Deep Dive

SKILL.md adalah jantung dari setiap skill. File ini menentukan **kapan** skill dipanggil dan **bagaimana** agent menggunakannya.

## Struktur SKILL.md

```markdown
---
name: nama-skill
description: Penjelasan lengkap tentang apa yang dilakukan skill ini dan kapan harus digunakan.
---

# Judul Skill

## Instruksi penggunaan
...
```

## YAML Frontmatter (Bagian Kritis)

### `name` (Wajib)
Nama skill dalam format hyphen-case.
```yaml
name: search-cluster
```

### `description` (Wajib)
Ini adalah **mekanisme trigger utama**. Agent membaca description untuk menentukan apakah skill ini relevan dengan permintaan user. Tulis dengan sangat jelas dan komprehensif.

**Contoh Buruk:**
```yaml
description: Skill untuk email.
```

**Contoh Bagus:**
```yaml
description: Professional email delivery system using the Resend API and Python-based HTML templating (Jinja2). Use when user asks to "send email", "notify me", "send report".
```

**Tips menulis description yang bagus:**
1. Jelaskan **APA** yang dilakukan skill.
2. Jelaskan **TEKNOLOGI** yang dipakai.
3. Berikan **CONTOH TRIGGER** (kata kunci yang mungkin diucapkan user).
4. Opsional: jelaskan kapan skill ini **TIDAK** boleh dipakai.

## Markdown Body (Instruksi)

Body hanya dimuat **SETELAH** skill ter-trigger. Jadi jangan taruh informasi "When to Use" di body, karena sudah terlambat. Itu tugasnya `description`.

### Prinsip Penulisan Body
1. **Gunakan bentuk imperatif**: "Run the script", bukan "You should run the script".
2. **Concise is key**: Context window adalah barang publik. Setiap baris harus worth tokennya.
3. **Jangan jelaskan yang sudah diketahui AI**: AI sudah tahu cara pakai `git`, `python`, dll.
4. **Maksimal 500 baris**: Jika lebih, pecah ke `references/`.

### Template Body yang Efektif
```markdown
# Nama Skill

## Setup (jika diperlukan)
Langkah instalasi atau konfigurasi.

## Usage
Cara penggunaan utama dengan contoh command.

## Advanced
Link ke references untuk detail lebih lanjut.
```

## Degrees of Freedom

Sesuaikan tingkat detail instruksi dengan tingkat kerapuhan tugas:

| Level | Kapan | Contoh |
| :--- | :--- | :--- |
| **Tinggi** (teks biasa) | Banyak pendekatan valid | "Buat UI yang menarik" |
| **Sedang** (pseudocode) | Ada pola preferensi | "Gunakan pattern X, variasi diperbolehkan" |
| **Rendah** (script rigid) | Operasi rapuh/kritis | "Jalankan `scripts/deploy.sh` tanpa modifikasi" |

Analoginya: jembatan sempit di tebing butuh pagar pembatas (low freedom), padang terbuka bisa lewat mana saja (high freedom).
