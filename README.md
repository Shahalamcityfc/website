# Shah Alam City FC

Kod laman rasmi SACFC dalam Bahasa Malaysia dan English. Pakej serahan 9 Disember 2026 ini berasaskan versi 32 laman kelab. Halaman web dan aset sedia untuk dipratonton dalam folder `dist/`.

[Laman rasmi SACFC](https://shah-alam-city-fc.latifi-bakhra85.chatgpt.site)

## Simpan dalam GitHub

1. Ekstrak ZIP. Cari folder yang mengandungi fail README ini bersama `dist/`, `scripts/` dan `.github/`.
2. Cipta atau buka repository GitHub kelab. Dalam GitHub Desktop, clone repository itu ke komputer.
3. Salin **semua kandungan** dari folder README ke dalam folder repository. Pastikan `.github/workflows/pages.yml` turut disalin. Gunakan pilihan paparan fail tersembunyi jika perlu.
4. Dalam GitHub Desktop, tulis ringkasan seperti “Serahan laman SACFC 12 Disember 2026”, klik **Commit**, kemudian **Push origin**. Semak di GitHub bahawa `dist/index.html` dan `scripts/build_pages.py` boleh dibuka.

Langkah ini melengkapkan serahan kod. Bahagian GitHub Pages di bawah adalah untuk kelab yang memilih GitHub sebagai hos laman.

## Terbitkan melalui GitHub Pages

1. Pastikan fail projek berada pada branch lalai repository. Buka **Settings → Pages** dan pilih **GitHub Actions** sebagai sumber penerbitan.
2. Buka **Actions → Publish SACFC website → Run workflow**. Pilih branch yang hendak diterbitkan dan klik **Run workflow**.
3. Selepas tugas **deploy** berjaya, buka URL di sebelah **github-pages**. Cuba tukar BM/EN pada halaman akademi dan buka semula pautan penajaan daripada PDF profil kelab.

Pengurus memilih masa pelancaran dengan menjalankan workflow ini secara manual. Ia menggunakan alamat yang diberikan oleh GitHub Pages untuk pautan bahasa, metadata perkongsian dan pautan laman dalam PDF. Hanya kandungan `dist/` diterbitkan. Ulang langkah kedua untuk menerbitkan perubahan seterusnya.

[Panduan GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages) · [Panduan menjalankan workflow](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow)

## Pratonton di komputer

Buka Terminal di folder yang mengandungi README ini. Dengan Python 3.10 atau lebih baharu, jalankan perintah berikut.

```sh
python3 -m http.server 8000 --directory dist
```

Pada Windows, gunakan `py -m http.server 8000 --directory dist`. Buka [laman English](http://localhost:8000/) atau [laman Bahasa Malaysia](http://localhost:8000/bm/) dalam pelayar. Tekan Ctrl+C untuk menutup pratonton.

## Kemas kini kandungan

| Perubahan | Fail atau folder |
| --- | --- |
| Halaman utama | `scripts/city_home.py` untuk susun atur dan `scripts/build_pages.py` untuk berita kelab |
| Akademi, pendaftaran, pegawai, penaja, nombor telefon dan pautan sosial | `scripts/build_pages.py` |
| Keputusan perlawanan dan program 2027 | `scripts/match_results.py` dan `scripts/season_programme.py` |
| Teks BM dan mesej borang WhatsApp | `scripts/translations_ms.py` dan `dist/language.js` |
| Nombor penerima borang pertanyaan WhatsApp | `dist/app.js` |
| Rupa laman, logo, gambar, poster dan PDF | `dist/styles.css`, `dist/city-concept.css` dan `dist/assets/` |

Selepas mengubah kandungan Python, jalankan `python3 scripts/build_pages.py` atau `py scripts/build_pages.py` pada Windows. Skrip menjana semula halaman English dalam `dist/` dan BM dalam `dist/bm/`. Simpan perubahan kod sumber dan fail yang dijana dalam commit yang sama. Jika ada teks baharu, tambah terjemahannya dalam `scripts/translations_ms.py`.

## Nota pelancaran 12 Disember

- Berita utama, artikel pemilihan Elit U14 dan poster dalam pakej ini menunjukkan **Sabtu, 12 Disember 2026, jam 8.00 pagi**, di **Footballhub @ Bandar Seri Coalfields**. Halaman BM dan English memaparkan poster rasmi berbahasa Inggeris yang sama. Kedua-dua versi menyediakan maklumat acara dalam bahasa halaman masing-masing.
- Pendaftaran akademi biasa melalui WhatsApp Syamim. Pemilihan Elit U14 mempunyai pautan berasingan untuk Coach Kamen dan Coach Akil. Borang penajaan menyediakan mesej untuk nombor kelab. Pengunjung melengkapkan penghantaran di WhatsApp.
- Sebelum berkongsi URL baharu kepada ibu bapa, buka pautan pendaftaran pada telefon dan semak nama penerima di WhatsApp. Selepas sesi Elit U14 selesai, kemas kini status pemilihan jika pengambilan sudah ditutup.
