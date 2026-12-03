# Kandidat Judul TA Terinspirasi `pkmKC.txt` — Plafon Biaya Rp 3.000.000

**Tanggal:** 2026-12-03
**Registry:** `IDEA-068` … `IDEA-072` (status `DRAFT`, belum melalui 4 Tes Kegagalan)
**Acuan pendanaan:** `pkmKC.txt` — 145 judul PKM-KC yang lolos pendanaan (referensi mutlak menurut pengguna)

---

## 0. Catatan Kejujuran Sebelum Membaca

> ### ⚠️ AUDIT 2026-12-04 — TIGA DARI LIMA KANDIDAT LAMA HARUS DIBUANG
>
> Setelah pengguna meminta ide yang bebas dari kesalahan seperti 068/073, saya menjalankan prosedur yang benar: **cari dulu apa yang sudah ada, baru usulkan**. Hasilnya menghapus sebagian besar dokumen ini.
>
> | ID | Status | Alasan |
> |---|---|---|
> | `IDEA-068` | **GUGUR** | Dinamometer murah sudah ada & akurat (Camry r=0,97–0,99) |
> | `IDEA-069` | **GUGUR** | "A frugal arduino-based spirometer" — **Arduino + sensor tekanan diferensial + 3D print + Venturi**, FEV1 ICC 0,97 vs spirometer CE (DOI `10.3389/fbioe.2025.1664127`). Ini rancangan saya, sudah dipublikasikan 2025 |
> | `IDEA-070` | **GUGUR** | "Economically viable electromechanical tensile testing equipment" — Arduino Nano + load cell + motorized linear stage, **persis** rancangan saya (HardwareX 2024, DOI `10.1016/j.ohx.2024.e00546`) |
> | `IDEA-071` | **GUGUR** | CabD low-cost detector 650/700/900 nm, akurasi 93,86%/90,24% (DOI `10.3389/fpls.2026.1887710`); PhotoFolia smartphone MAE 1,2 SPAD |
> | `IDEA-072` | **GUGUR** | Hanya menyentuh satu besaran; match assessment menghasilkan nol dokumen → ide tidak punya pendukung, bukan bukti celah |
> | `IDEA-073` | **GUGUR** | Depth-camera FTSS r=0,813 sudah tervalidasi |
>
> **Pelajaran yang saya terapkan sekarang:** ide yang baik **tidak** dibuktikan oleh "saya tidak menemukan yang serupa". Ketidakhadiran bukti **bukan** bukti ketiadaan. Untuk dokumen ini, setiap kandidat baru wajib punya **satu celah yang disebutkan secara eksplisit oleh sumber** — bukan celah yang saya simpulkan dari pencarian kosong.
>
> Kandidat baru: **`IDEA-075`** (§10), dengan celah yang dinyatakan sumbernya sendiri.

1. **`WebSearch` di sesi ini mengembalikan hasil kosong.** Karena itu **tidak ada satu pun harga komponen di dokumen ini yang terverifikasi.** Semua angka RAB adalah **estimasi kelas komponen**, bukan hasil pengecekan toko. Wajib dicek ulang di marketplace/toko lokal sebelum dipakai di proposal.
2. **`pkmKC.txt` hanya berisi judul**, tanpa metode, luaran, atau bukti teknis. Judul yang lolos dana di sana **bukan bukti** bahwa turunannya akan lolos. Yang bisa diambil dari file itu hanya **pola**.
3. **Standar teknis** (ASTM/ISO/IEEE/AWGS/ATS-ERS) yang dirujuk di bawah **belum diverifikasi teksnya** di sesi ini. Semua ditandai `[verifikasi]`. Tidak ada nomor standar yang dikarang; yang ditulis adalah standar yang memang dikenal ada.
4. **Tidak ada angka prevalensi, akurasi, atau efisiensi yang dikarang.** Untuk `IDEA-068`, data prevalensi Indonesia **berhasil diperoleh** dari abstrak Europe PMC dan dicatat lengkap di §2.3 beserta status verifikasinya; nilai ambang AWGS masih berasal dari rekam indeks, bukan PDF primer.
5. Semua ide di sini berstatus **`DRAFT`** — belum dievaluasi, belum boleh diklaim layak.
6. **Kepatuhan pedoman PKM yang sudah diperiksa (berdasarkan daftar kesalahan umum yang diberikan pengguna):** judul ≤20 kata (§2.1 sudah dipangkas dari 21), tidak memakai akronim tidak baku, permasalahan aktual (ambang batas sedang direvisi), RAB tidak memuat honorarium/sewa/penyimpanan data dan **tiap item < Rp 1.000.000** (§2.7 — anak timbangan Rp 250.000, load cell Rp 350.000, semuanya di bawah plafon item), serta luaran dinyatakan. **Yang belum bisa saya verifikasi: format penulisan (font/margin) dan buku pedoman resmi PKM-KC 2026** — keduanya wajib Anda cek sendiri ke pedoman resmi.
7. **RAB berisiko gugur administratif sesuai poin 3 pedoman.** Pengadaan alat yang sifatnya "satu set instrumen" perlu dipecah per item di bawah Rp 1.000.000 dan dijelaskan bahwa ini komponen penelitian, bukan pembelian alat laboratorium. Jangan menulis "membeli dinamometer" — tulis "komponen pengembangan prototipe".

---

## 0b. Catatan Pembaruan 068 (setelah data diperoleh)

Bagian 068 telah **didalami ulang** dengan data nyata. Ada satu perubahan arah yang penting:

- **Premis lama:** "sarkopenia penting, alatnya mahal." Premis ini benar tetapi **dangkal**.
- **Premis baru (lebih kuat):** Indonesia sedang **merevisi ambang batas** sarkopenia (28/18 kg dari AWGS 2019 vs 21,15/14,34 kg usulan Indonesia), sementara **selisih antar-alat ukur dilaporkan mencapai 9,44 kg** — lebih besar daripada selisih antar-ambang yang diperdebatkan. Jadi akar masalahnya adalah **ketiadaan alat murah yang galatnya terkarakterisasi**, bukan semata harga.
- **Konsekuensi pada rancangan:** pembeda bukan lagi "murah", melainkan **pegangan yang dapat disetel + posisi tercatat otomatis + kalibrasi lapang + analisis kesepakatan Bland–Altman**.
- **Judul yang disarankan berubah** (lihat §2.1 versi baru di bawah): menonjolkan karakterisasi galat, bukan sekadar "berbiaya rendah".

---

## 1. Ringkasan Kandidat

| ID | Esensi | Biaya estimasi | Vonis | Validator utama | Warisan pola dari `pkmKC.txt` |
|---|---|---|---|---|---|
| `IDEA-073` | Stasiun skrining tiga komponen AWGS | ± Rp 2,12 jt | **Lebih kuat untuk PKM-KC** | Beban mati + video 60 fps | baris 12 SPORTIFY; baris 13 |
| `IDEA-068` | Dinamometer genggam untuk skrining sarkopenia | ± Rp 1,26 jt | **Aman untuk TA**, tipis untuk PKM-KC | Beban mati (traceable) + test-retest | baris 12 SPORTIFY; baris 13 |
| `IDEA-069` | Spirometer portabel FEV1/FVC | ± Rp 1,51 jt | **Bisa, dengan syarat** | Kalibrasi volumetrik gravimetri | baris 100 NEUMASCOPE; baris 60 |
| `IDEA-070` | Alat uji tarik mini untuk spesimen cetak 3D | ± Rp 2,24 jt | **Bisa, dengan syarat** | Beban mati + UTM pembanding | baris 13 (paling langsung) |
| `IDEA-071` | Klorofilmeter optik dua panjang gelombang | ± Rp 1,51 jt | **Bisa, risiko sedang** | Spektrofotometer lab | baris 66 CERCO-SMART; baris 123 |
| `IDEA-072` | Rig uji efisiensi termal kompor biomassa (WBT) | ± Rp 1,61 jt | **Bisa, paling mandiri** | Neraca massa bahan bakar + neraca air | baris 79 gasifier sekam; baris 111 ADEM |

Biaya = komponen inti saja. **Belum termasuk** kotak/enclosure, PCB custom, ongkos kirim, dan biaya tak terduga (sisakan 15–20%).

---

## 2. `IDEA-068` — Dinamometer Genggam untuk Skrining Sarkopenia

### 2.1 Judul kerja (sudah diperbaiki: ≤20 kata sesuai pedoman PKM)

1. **Rancang Bangun Dinamometer Genggam dengan Lebar Pegangan Disetel dan Karakterisasi Galat untuk Skrining Sarkopenia Lansia Indonesia** — **16 kata** ← **rekomendasi utama**
2. **Dinamometer Genggam Terkalibrasi dengan Pencatatan Lebar Pegangan untuk Skrining Sarkopenia pada Lansia Indonesia** — **13 kata**
3. **Rancang Bangun Dinamometer Genggam Berbasis Load Cell dengan Kalibrasi Beban Mati untuk Skrining Sarkopenia di Posyandu** — **17 kata**

**Koreksi penting:** varian sebelumnya ("…Karakterisasi Galat untuk Pengukuran Kekuatan Cengkeram pada Lansia Indonesia") berjumlah **21 kata** — **melanggar batas maksimal 20 kata** pada pedoman PKM. Sudah dipangkas.

**Alasan perubahan isi:** varian lama ("…Berbiaya Rendah…") menjual harga sebagai pembeda. Itu lemah, karena produk murah sudah banyak di pasaran (Camry, GripAble, K-Force). Varian baru menjual **lebar pegangan yang dapat disetel + karakterisasi galat + pencatatan posisi**.

### 2.1b Judul alternatif jika pembimbing menuntut nuansa klinis

4. **Instrumen Ukur Kekuatan Genggam Terkalibrasi untuk Penetapan Ambang Batas Sarkopenia Indonesia** — 12 kata

### 2.1c ⚠️ Kelemahan terbesar ide ini (harus dibaca sebelum memilih)

**Dinamometer murah sudah ada dan sudah terbukti cukup akurat.** Studi pada 120 orang dewasa India melaporkan Camry (dinamometer digital harga ratusan ribu) berkorelasi **0,97 (tangan dominan) dan 0,99 (non-dominan)** terhadap Jamar (DOI `10.1016/j.jham.2025.100291`). Artinya klaim "belum ada alat murah" **salah** dan tidak boleh dipakai.

Jika pembeda satu-satunya adalah harga, ide ini akan gugur dengan pola yang **sama persis seperti `MISTAKE-002`** (kalah dari produk komersial murah). Pembeda yang masih tersisa dan harus dipertahankan:

1. **Lebar pegangan dapat disetel + posisinya tercatat otomatis** — Camry, GripAble, dan K-Force memakai lebar tetap; K-Force bahkan terbukti reliabilitasnya turun karena itu (DOI `10.1177/17589983251347238`).
2. **Kalibrasi tertelusur dengan beban mati + prosedur lapangan** — alat konsumen tidak menyertakan sertifikat kalibrasi maupun cara mengkalibrasi ulang.
3. **Karakterisasi galat yang dipublikasikan untuk populasi lansia Indonesia** — belum ada.
4. **Keterjangkauan perawatan** (bisa diperbaiki lokal, bukan barang impor sekali pakai).

**Vonis jujur:** keempat pembeda itu **cukup untuk skripsi** (karena skripsi menilai kualitas karakterisasi, bukan kebaruan produk), tetapi **tipis untuk PKM-KC** yang menuntut novelty kuat. Jangan memakai ide ini untuk PKM-KC tanpa menambah satu unsur baru yang benar-benar berbeda.

### 2.2 Akar permasalahan — disusun berlapis

Premis awal saya sebelumnya ("harganya mahal") ternyata **terlalu dangkal**. Setelah menelusuri datanya, akar masalahnya lebih tajam dan justru membuka celah penelitian yang nyata.

**Lapis 1 — Angkanya besar dan sudah diukur di Indonesia.**
Analisis sekunder data Survei Longitudinal Indonesia (ILAS) 2023 terhadap 1.598 lansia berusia 60 tahun ke atas yang **memiliki pengukuran kekuatan genggam yang sah** menemukan **51,1% mengalami "possible sarcopenia"** memakai ambang AWGS 2019. Penulisnya secara eksplisit merekomendasikan **integrasi pengukuran kekuatan genggam rutin** ke layanan kesehatan masyarakat dan keperawatan komunitas. Sumber: Halilintar & Pujiyanto, *Belitung Nursing Journal*, 2026, DOI `10.33546/bnj.4368`.

**Catatan tentang rentang angka 9,1%–59%.** Rentang itu berasal dari halaman berita BPOM (dikutip dari pernyataan Deputi BPOM), dan **halaman tersebut tidak menyebut kriteria diagnosis, alat ukur, maupun angka SARC-F 17,6%** — klaim SARC-F itu tidak saya temukan di sumbernya sehingga tidak saya pakai. Rentang 9,1–59% terlalu lebar untuk dipakai sebagai dasar argumen; yang saya pakai adalah angka dari studi ber-metode (51,1%, 45,5%, 41,4%). **Rentang lebar itu sendiri justru bukti tambahan untuk argumen utama: hasil pengukuran sarkopenia di Indonesia sangat tidak seragam** — dan ketidakseragaman itu sebagian datang dari alat serta ambang yang berbeda.

**Lapis 2 — Ambang batasnya sedang diperdebatkan di Indonesia.**
Studi multisentris Indonesia (Setiati dkk., *Frontiers in Medicine*, 2025, DOI `10.3389/fmed.2025.1536848`) menyusun ambang **khusus Indonesia** dari data orang sehat usia 20–39 tahun dan mendapat angka **21,15 kg (pria) dan 14,34 kg (wanita)** — jauh di bawah ambang AWGS 2019 sebesar **28 kg (pria) dan 18 kg (wanita)**. Alasan mereka menyusun ambang baru: ambang AWGS 2019 menghasilkan prevalensi "possible sarcopenia" yang **tidak wajar tingginya**. Dua studi Indonesia lain juga melaporkan angka tinggi (45,5% pada studi multisentris di *Annals of Geriatric Medicine and Research*, DOI `10.4235/agmr.24.0144`; 41,4% pada pasien diabetes di puskesmas, *Folia Medica*, DOI `10.3897/folmed.68.e184141`).

**Lapis 3 — Perdebatan itu tidak bisa diselesaikan tanpa alat ukur yang dapat dipercaya.**
Inilah inti sesungguhnya. Jika ambang batas sedang dipertanyakan (28/18 kg vs 21,15/14,34 kg), maka **setiap angka pembanding hanya bermakna bila diukur dengan alat yang terkalibrasi dan hasilnya dapat dibandingkan antar-alat dan antar-lokasi.** Kenyataannya:

- Dua dinamometer digital yang sama-sama dipakai dalam penelitian dapat berbeda jauh. GripAble menghasilkan bacaan rata-rata **63,3% dari nilai Jamar**, dengan selisih rata-rata **9,44 kg** (DOI `10.1177/17589983251322537`). Selisih 9,44 kg itu **lebih besar daripada selisih dua ambang batas yang sedang diperdebatkan** (28 vs 21,15 kg beda 6,85 kg). Artinya: perbedaan alat bisa lebih besar daripada perbedaan teori yang ingin diuji.
- Dinamometer Camry EH101 terhadap Jamar: korelasi 0,82 dan 0,81 dengan **kesepakatan yang hanya moderat dan ada pencilan** (DOI `10.22540/jfsf-11-101`). Pada subjek lain korelasinya tinggi (0,97–0,99, DOI `10.1016/j.jham.2025.100291`) — menunjukkan kesepakatan antar-alat **tidak stabil**.
- Alat dengan lingkar pegangan lebih kecil **dan tanpa lebar genggam yang dapat disetel** (K-Force) memiliki **kesepakatan absolut yang tidak stabil** dan bacaan lebih rendah daripada Jamar Plus+; ukuran tangan menurunkan reliabilitasnya (DOI `10.1177/17589983251347238`).
- Lebar pegangan memang mengubah hasil: pada studi pegangan pistol, rentang pegangan **4–7 cm memengaruhi gaya genggam maksimal dan submaksimal** (DOI `10.1177/001872089303500311`).
- Bahkan protokol pengukuran ikut menentukan: pada tinjauan sistematis pengukuran pada penyandang Down syndrome, **semakin rinci posisi tubuh, lengan, siku, dan pergelangan yang dikendalikan, semakin tinggi nilai yang tercatat** (DOI `10.1080/07853890.2025.2453077`).

**Lapis 4 — Akibat praktis di lapangan.**
Rekomendasi "ukur genggaman secara rutin" berbenturan dengan kenyataan: dinamometer riset berharga jutaan dan langka, alat mekanis murah tidak punya bukti kalibrasi, dan hasilnya dicatat di kertas sehingga tidak ada jejak. Konsekuensinya, data yang dipakai untuk memperdebatkan ambang batas Indonesia **berasal dari alat dan protokol yang tidak seragam**.

**Kesimpulan akar masalah (satu paragraf):**
> Persoalannya bukan sekadar "alatnya mahal", melainkan bahwa **Indonesia sedang merevisi ambang batas sarkopenia, tetapi belum punya alat ukur murah yang terkalibrasi dan dapat dibandingkan untuk menghasilkan data pembanding yang sah.** Selisih antar-alat (hingga 9,44 kg) lebih besar daripada selisih antar-ambang yang diperdebatkan. Karena itu, pekerjaan yang benar bukan menambah satu alat murah lagi, melainkan **menghasilkan alat murah yang galatnya terkarakterisasi, dapat dikalibrasi ulang di lapangan, dan hasilnya dapat dibandingkan dengan alat referensi** — sehingga ia dapat dipakai sebagai instrumen pengumpulan data, bukan sekadar mainan.

### 2.3 Dari mana datanya — tabel sumber

| Klaim | Angka | Sumber | Status |
|---|---|---|---|
| Ambang genggaman AWGS 2019 | <28 kg pria, <18 kg wanita; kategori "possible sarcopenia" untuk layanan primer | Chen dkk., *JAMDA*, 2020, DOI `10.1016/j.jamda.2019.12.012` | Nilai diperoleh dari rekam Europe PMC; **PDF primer belum dibaca** `[verifikasi]` |
| Prevalensi possible sarcopenia Indonesia | 51,1% dari 1.598 lansia (ILAS 2023) | Halilintar & Pujiyanto, *Belitung Nursing Journal*, 2026, DOI `10.33546/bnj.4368`, PMC13122478 | Terverifikasi dari abstrak |
| Ambang khusus Indonesia | 21,15 kg pria / 14,34 kg wanita | Setiati dkk., *Frontiers in Medicine*, 2025, DOI `10.3389/fmed.2025.1536848`, PMC12311804 | Terverifikasi dari abstrak |
| Prevalensi lain di Indonesia | 45,5% (multisentris); 41,4% (puskesmas, DM) | DOI `10.4235/agmr.24.0144`; DOI `10.3897/folmed.68.e184141` | Terverifikasi dari abstrak |
| Selisih antar-alat | GripAble = 63,3% Jamar; beda rata-rata 9,44 kg | DOI `10.1177/17589983251322537`, PMC11909645 | Terverifikasi dari abstrak |
| Kesepakatan antar-alat tidak stabil | r = 0,82/0,81 (Camry vs Jamar, moderat, ada pencilan) | DOI `10.22540/jfsf-11-101`, PMC13223535 | Terverifikasi dari abstrak |
| Tanpa lebar genggam dapat disetel → reliabilitas turun | K-Force: kesepakatan absolut tidak stabil, bacaan lebih rendah | DOI `10.1177/17589983251347238`, PMC12158969 | Terverifikasi dari abstrak |
| Lebar pegangan mengubah gaya | Rentang 4–7 cm memengaruhi gaya maksimal & submaksimal | *Human Factors*, 1993, DOI `10.1177/001872089303500311` | Terverifikasi dari abstrak |
| Rincian protokol menaikkan nilai tercatat | Semakin rinci posisi dikendalikan → nilai lebih tinggi | DOI `10.1080/07853890.2025.2453077`, PMC11755743 | Terverifikasi dari abstrak |
| Reliabilitas test-retest alat digital | ICC 0,96 (95% CI 0,94–0,98) | DOI `10.1016/j.jesf.2026.200476`, PMC13127334 | Terverifikasi dari abstrak |

**Catatan metodologis jujur:** nilai ambang AWGS (28/18 kg) saya peroleh dari **rekam indeks Europe PMC**, bukan dari PDF aslinya (beberapa sumber langsung mengembalikan 403/404). Nilai itu konsisten dengan ringkasan beberapa artikel lain, tetapi **tetap wajib dicek ke dokumen primer** sebelum masuk proposal. Sisanya berasal dari abstrak yang benar-benar terbaca.

### 2.4 Kesulitan teknis yang nyata (diperbarui dengan bukti)

| Kesulitan | Bukti bahwa ini nyata | Cara menanganinya |
|---|---|---|
| **Lebar pegangan (handle span)** | Rentang 4–7 cm mengubah gaya genggam maksimal & submaksimal (DOI `10.1177/001872089303500311`); alat tanpa lebar dapat disetel punya kesepakatan absolut tidak stabil (DOI `10.1177/17589983251347238`) | Handle **dapat disetel**, posisinya **dicatat dan dilaporkan** di setiap pengukuran; kalibrasi pada lebih dari satu posisi |
| **Ukuran tangan subjek** | Ukuran tangan menurunkan reliabilitas dan menggeser bacaan (DOI `10.1177/17589983251347238`) | Laporkan panjang/lebar tangan; sediakan minimal 3 posisi pegangan; jangan memaksa satu posisi untuk semua |
| **Protokol posisi tubuh** | Rincian posisi tubuh/lengan/siku/pergelangan menaikkan nilai tercatat (DOI `10.1080/07853890.2025.2453077`) | Protokol tetap (duduk, siku 90°, pergelangan netral), ditulis verbatim di metode, tidak diubah |
| **Kesepakatan antar-alat** | GripAble hanya 63,3% Jamar, beda 9,44 kg; Camry r=0,82 dengan pencilan | Uji kesepakatan (Bland–Altman), **bukan hanya korelasi**; laporkan bias sistematis dan batas kesepakatan |
| **Kelurusan beban** | Momen lentur membuat bacaan bias | Mekanik satu sumbu; uji beban mati pada beberapa sudut untuk mengukur galat |
| **Drift dan creep load cell** | Load cell murah drift terhadap suhu, creep saat dibebani | Zero-tracking saat idle; ambil puncak singkat (<5 s), bukan beban kontinu |
| **Penskalaan HX711** | Noise dan gain terbatas | Rata-rata bergerak, laju sampel tetap, kalibrasi dua titik |
| **Definisi "kekuatan genggam"** | Puncak vs rata-rata 3 detik memberi angka berbeda | Tetapkan satu operasionalisasi (mis. puncak maksimum dari 3 percobaan) dan jangan diubah |
| **Etika subjek manusia** | Melibatkan lansia | Izin komite etik + informed consent; bukan formalitas |

### 2.5 Abstrak (siap pakai, ~250 kata)

> Sarkopenia, yaitu penurunan massa dan kekuatan otot terkait usia, meningkatkan risiko jatuh, hilangnya kemandirian, dan beban biaya perawatan pada lansia. Kelompok kerja Asia (AWGS 2019) menetapkan kekuatan cengkeram genggam di bawah 28 kg pada pria dan 18 kg pada wanita sebagai penanda kekuatan otot rendah, dan kategori "possible sarcopenia" dirancang khusus untuk layanan primer dan komunitas. Di Indonesia, analisis data Survei Longitudinal Indonesia 2023 pada 1.598 lansia melaporkan 51,1% mengalami possible sarcopenia, sehingga pengukuran genggaman rutin direkomendasikan. Namun ambang batas tersebut sedang ditinjau: studi multisentris Indonesia mengusulkan ambang 21,15 kg untuk pria dan 14,34 kg untuk wanita karena ambang AWGS dinilai menghasilkan prevalensi yang tidak wajar. Perdebatan ini tidak dapat diselesaikan tanpa alat ukur yang terkalibrasi, sebab studi antar-alat melaporkan perbedaan bacaan hingga 9,44 kg, lebih besar daripada selisih antar-ambang yang diperdebatkan, dan alat tanpa lebar genggam yang dapat disetel menunjukkan kesepakatan absolut yang tidak stabil. Penelitian ini merancang bangun dinamometer genggam digital berbiaya rendah berbasis load cell dan modul HX711 dengan pegangan yang dapat disetel dan posisinya tercatat otomatis. Validasi dilakukan melalui kalibrasi statis dengan beban mati bersertifikat pada beberapa titik dan beberapa posisi pegangan untuk menetapkan linearitas, histeresis, dan galat; uji reliabilitas test-retest; serta analisis kesepakatan terhadap dinamometer referensi menggunakan Bland–Altman. Luaran yang ditargetkan adalah prototipe terkarakterisasi, prosedur kalibrasi lapangan yang dapat direplikasi, dan laporan galat serta batas kesepakatan. Penelitian dibatasi pada pengukuran kekuatan genggam dan tidak menegakkan diagnosis sarkopenia.

### 2.6 Versi bahasa mudah dipahami (untuk presentasi / awam)

> **Masalahnya begini.** Dokter punya patokan: kalau kekuatan genggam lansia di bawah 28 kg (pria) atau 18 kg (wanita), itu tanda ototnya lemah. Tapi ketika patokan ini dipakai di Indonesia, hasilnya hampir separuh lansia (51,1%) dianggap berisiko. Banyak peneliti Indonesia merasa angka itu terlalu tinggi, lalu membuat patokan sendiri: 21,15 kg dan 14,34 kg.
>
> **Kenapa ini jadi masalah besar?** Karena untuk memutuskan patokan mana yang benar, orang harus membandingkan hasil pengukuran dari banyak tempat. Masalahnya, alat yang berbeda memberi angka yang berbeda. Ada alat yang hasilnya cuma 63% dari alat standar — selisihnya 9,44 kg. Selisih alat itu **lebih besar** daripada selisih dua patokan yang sedang diperdebatkan. Jadi bisa jadi yang diperdebatkan sebenarnya bukan tubuh lansia, tapi alat ukurnya.
>
> **Yang akan saya buat.** Alat genggam murah (sekitar 1,2 juta) yang: (1) bisa dikalibrasi sendiri pakai anak timbangan, (2) peganganinya bisa diatur karena besar tangan orang beda-beda, dan (3) mencatat angka beserta posisi pegangan dan waktunya, bukan ditulis tangan.
>
> **Kenapa ini skripsi, bukan cuma bikin alat.** Karena yang saya buktikan bukan "alatnya menyala", tapi **seberapa salah alat ini** — dan apakah kesalahannya cukup kecil untuk dipakai mengambil keputusan. Itu pertanyaan yang bisa dijawab dengan angka, dan bisa gagal dengan jujur.

### 2.7 RAB (estimasi, wajib dicek ulang)

| Komponen | Fungsi | Estimasi |
|---|---|---|
| Load cell tipe S atau beam 50 kg | Elemen sensing gaya | Rp 350.000 |
| Modul HX711 | Penguat + ADC 24-bit | Rp 25.000 |
| Mikrokontroler (ESP32/STM32) | Akuisisi + penyimpanan | Rp 60.000 |
| OLED/TFT kecil | Tampilan hasil | Rp 90.000 |
| Modul SD/RTC | Log pengukuran + waktu | Rp 40.000 |
| Baterai + charger + regulator | Daya portabel | Rp 120.000 |
| Mekanik handle (aluminium/PLA + baut) | Struktur & jarak pegangan | Rp 250.000 |
| Anak timbangan kalibrasi kelas M1/M2 (1–5 kg) | **Ground truth** | Rp 250.000 |
| PCB, kabel, konektor, misc | Perakitan | Rp 75.000 |
| **TOTAL** | | **± Rp 1.260.000** |

Sisa ± Rp 1,7 juta dari plafon Rp 3 juta — cukup untuk cadangan komponen rusak dan penggantian load cell.

### 2.8 Referensi (status diverifikasi atau belum, dinyatakan jujur)

**Sudah terbaca abstraknya di sesi ini (Europe PMC):**

1. Chen LK dkk. *Asian Working Group for Sarcopenia: 2019 Consensus Update on Sarcopenia Diagnosis and Treatment.* JAMDA, 2020. DOI `10.1016/j.jamda.2019.12.012`. — Ambang genggam 28 kg/18 kg; kategori "possible sarcopenia". **Nilai dari rekam indeks, PDF primer belum dibaca** `[verifikasi]`.
2. Halilintar VD, Pujiyanto. *Unseen burden: Prevalence and determinants of possible sarcopenia in Indonesian older adults.* Belitung Nursing Journal, 2026. DOI `10.33546/bnj.4368`. PMC13122478. — 51,1% dari 1.598 lansia ILAS 2023.
3. Setiati S dkk. *Indonesian optimal sarcopenia cutoff values of calf circumference, muscle strength, and physical performance.* Frontiers in Medicine, 2025. DOI `10.3389/fmed.2025.1536848`. PMC12311804. — Ambang Indonesia 21,15 kg / 14,34 kg.
4. *Co-occurrence of Frailty, Possible Sarcopenia, and Malnutrition in Community-Dwelling Older Outpatients.* Annals of Geriatric Medicine and Research, 2025. DOI `10.4235/agmr.24.0144`. PMC12010745. — 45,5% possible sarcopenia.
5. *Calf and mid-upper arm circumference as screening tools for sarcopenia in elderly diabetics.* Folia Medica, 2026. DOI `10.3897/folmed.68.e184141`. — 41,4% di puskesmas.
6. *Establishing the reliability and validity for GripAble.* Hand Therapy, 2025. DOI `10.1177/17589983251322537`. PMC11909645. — 63,3% dari Jamar, beda 9,44 kg.
7. *Validation of a Low-Cost Handheld Dynamometer Against a Standard Device … in Cirrhosis.* J Frailty Sarcopenia Falls, 2026. DOI `10.22540/jfsf-11-101`. PMC13223535. — Camry vs Jamar r=0,82/0,81, kesepakatan moderat.
8. *Reliability and validity of Camry dynamometer … in healthy Indian adults.* J Hand Microsurg, 2025. DOI `10.1016/j.jham.2025.100291`. PMC12206103. — r=0,97/0,99.
9. *Hand Size Reduces the Reliability of K-Force Grip Dynamometer.* Hand Therapy, 2026. DOI `10.1177/17589983251347238`. PMC12158969. — tanpa lebar dapat disetel → kesepakatan absolut tidak stabil.
10. *Pistol grip power tool handle and trigger size effects on grip exertions.* Human Factors, 1993. DOI `10.1177/001872089303500311`. — lebar pegangan 4–7 cm memengaruhi gaya.
11. *Handgrip strength measurement protocols in individuals with Down syndrome.* Annals of Medicine, 2025. DOI `10.1080/07853890.2025.2453077`. PMC11755743. — rincian protokol menaikkan nilai tercatat.
12. *Test-retest reliability of handgrip muscle function among Australian rules football athletes.* J Exerc Sci Fit, 2026. DOI `10.1016/j.jesf.2026.200476`. PMC13127334. — ICC 0,96 (0,94–0,98).

**Belum diperoleh / belum terverifikasi:**

- **EWGSOP2** — konsensus Eropa; belum berhasil diakses `[verifikasi]`.
- **Bland–Altman (1986, *The Lancet*)** — metode analisis kesepakatan yang dipakai di §2.5. Metode ini dikenal umum, tetapi **artikel aslinya belum saya buka di sesi ini**; kutip dari dokumen primer saat menulis bab metode `[verifikasi]`.
- **Protokol ASHT** (posisi standar pengukuran genggam) — pencarian tidak menemukan dokumen primer; **jangan mengutip angka posisi dari ingatan**.
- **Teks lengkap PDF** dari referensi 1–12 — yang terbaca adalah rekam indeks/abstrak.
- Pedoman posyandu / skrining lansia Kemenkes — belum diperoleh `[verifikasi]`.
- Datasheet HX711 dan load cell pabrikan — perlu diunduh sendiri (spesifikasi noise/drift).

### 2.9 Esensi

**Satu kalimat:** Indonesia sedang memperdebatkan batas "otot lemah", tetapi belum yakin alat ukurnya sendiri tidak lebih meleset daripada selisih yang diperdebatkan — penelitian ini membuat alat murah yang **galatnya diketahui**, agar perdebatan itu bisa dijawab dengan data.

**Kenapa ini bukan sekadar "bikin alat murah":** karena pembeda yang dijual bukan harga, melainkan **karakterisasi galat + prosedur kalibrasi lapangan + analisis kesepakatan (Bland–Altman)**, pada alat yang lebar pegangannya dapat disetel dan tercatat. Itu yang tidak diberikan produk murah di pasaran.

**Kekuatan:** ground truth keras; ada angka Indonesia yang bisa dikutip; ada celah nyata (ambang sedang direvisi); biaya paling rendah dari kelima kandidat.

**Kelemahan:** novelty alat rendah — nilai TA seluruhnya bergantung pada kualitas validasi. Butuh izin etik dan subjek lansia. Tanpa Bland–Altman dan tanpa karakterisasi galat, ini akan dinilai tugas praktikum.

### 2.10 Apakah masalah ini selama ini gagal teratasi? — penelusuran jujur

Pertanyaan Anda tepat: **"selama ini bisa teratasi nggak, kendalanya apa, gagal terus?"** Ini jawabannya, dipisah antara yang terbukti dan yang tidak.

**A. Yang sudah berhasil — jangan diklaim sebagai "belum ada solusi".**
- **Pengukuran genggaman sudah terbukti dapat dilakukan dan berguna.** Dinamometer digital murah (Camry) sudah terbukti berkorelasi 0,97–0,99 dengan Jamar (DOI `10.1016/j.jham.2025.100291`). Reliabilitas test-retest alat digital juga tinggi, ICC 0,96 (DOI `10.1016/j.jesf.2026.200476`).
- **Artinya: hambatan "alat" sudah sebagian teratasi oleh produk komersial.** Klaim "belum ada alat murah" adalah klaim yang salah dan mudah dijatuhkan reviewer.

**B. Yang belum teratasi — dan ini celah penelitiannya.**
- **Kesepakatan antar-alat tidak terjamin.** Meski beberapa alat berkorelasi tinggi, alat lain (GripAble) hanya 63,3% dari Jamar dengan selisih 9,44 kg, dan Camry pada subjek sirosis hanya r=0,82 dengan pencilan (DOI `10.22540/jfsf-11-101`). Jadi "murah dan akurat" tidak berlaku umum — **tergantung alat dan populasi**.
- **Lebar pegangan tetap tidak dapat disetel pada banyak alat**, dan itu terbukti menurunkan reliabilitas (DOI `10.1177/17589983251347238`).
- **Tidak ada prosedur kalibrasi lapangan yang disertakan produsen.** Alat konsumen tidak memberi cara memverifikasi bahwa alatnya masih benar setelah dipakai setahun.
- **Ambang batas untuk Indonesia belum final** — masih diperdebatkan (28/18 vs 21,15/14,34 kg).
- **Data di lapangan tidak seragam** — inilah sebabnya rentang prevalensi nasional melebar 9,1%–59%.

**C. Apakah "gagal terus"?**
Tidak. Ini bukan kegagalan berulang seperti ide ventilator atau alat diagnosis yang sering gugur. Ini **keterlambatan**: alat ukurnya sudah ada, tetapi **belum ada yang menstandarkan cara memakainya di Indonesia dan membuktikan galatnya**. Itu pekerjaan yang belum dikerjakan, bukan pekerjaan yang sudah gagal berkali-kali.

**D. Pembeda yang masih sah (dan harus dipertahankan):**
1. Lebar pegangan disetel + posisinya tercatat otomatis.
2. Kalibrasi tertelusur beban mati + prosedur lapangan yang bisa diulang kader.
3. Karakterisasi galat + kesepakatan (Bland–Altman) yang dipublikasikan untuk lansia Indonesia.
4. Dapat diperbaiki/dikalibrasi lokal, bukan barang impor sekali pakai.

**E. Vonis realistis:**
Cukup kuat untuk **skripsi** (yang dinilai kualitas karakterisasi). **Tipis untuk PKM-KC** (yang menuntut novelty produk). Lihat §2.1c.

### 2.11 Yang akan menggugurkan ide ini

- Tidak ada akses subjek lansia / izin etik tidak keluar → validasi reliabilitas tidak bisa dijalankan.
- Tidak ada dinamometer referensi **dan** pembimbing menuntut uji kesepakatan → turunkan klaim menjadi kalibrasi statis saja, atau ganti judul.
- Pembimbing menolak novelty rendah → pindah ke `IDEA-070` atau `IDEA-071`.

---

## 3. `IDEA-069` — Spirometer Portabel FEV1/FVC

### 3.1 Judul kerja (3 varian)

1. **Rancang Bangun Spirometer Portabel Berbasis Sensor Tekanan Diferensial untuk Pengukuran FEV1, FVC, dan Rasio FEV1/FVC dengan Validasi Volumetrik**
2. **SPIROKIT: Alat Uji Fungsi Paru Portabel Terkalibrasi untuk Skrining Awal pada Fasilitas Kesehatan Tingkat Pertama**
3. **Rancang Bangun Spirometer Berbiaya Rendah dengan Kurva Alir-Volume dan Kalibrasi Volumetrik Gravimetri sebagai Instrumen Skrining Awal**

### 3.2 Latar belakang — mengapa mendesak

Spirometri adalah pemeriksaan fungsi paru paling dasar dan menghasilkan **FV1, FVC, dan rasionya**. Pada penyakit obstruktif (asma, PPOK) rasio FEV1/FVC turun, karena FEV1 berkurang lebih besar daripada FVC; pada penyakit restriktif keduanya turun proporsional sehingga rasio bisa normal. Artinya **rasio saja tidak cukup untuk menegakkan diagnosis** — ini justru poin penting yang harus dinyatakan tegas di skripsi, karena banyak rancangan mahasiswa salah menyimpulkan.

Persoalan riilnya:
1. **Spirometer klinis berharga puluhan juta rupiah**, dan tidak semua puskesmas memilikinya.
2. **Alat periksa mandiri murah yang ada di pasaran tidak mengikuti kriteria keberterimaan** uji (mis. durasi embusan minimal, reprodusibilitas antar-manuver), sehingga hasilnya tidak dapat dipakai untuk keputusan klinis apa pun.
3. **Rujukan nilai normal (predicted value) tidak tersedia untuk populasi Indonesia** secara luas; ini harus dikelola jujur sebagai batasan, bukan disamarkan.

Yang membuat ini **layak TA**: spirometer punya **kalibrasi volumetrik yang benar-benar dapat dikerjakan** — suntikkan volume udara diketahui lewat sensor dan bandingkan hasil bacaan. Ini standar emas yang tidak mahal. Bedakan dengan algoritma AI yang sulit dibuktikan.

### 3.3 Kesulitan teknis yang nyata

| Kesulitan | Mengapa sulit | Cara menanganinya |
|---|---|---|
| **Sensor tekanan diferensial** | Sensitivitas tinggi dibutuhkan; sensor murah punya offset dan drift | Pilih sensor dengan rentang sesuai (mis. ± beberapa kPa), kompensasi suhu, zero sebelum tiap uji |
| **Pneumotakograf / resistor alir** | Geometri menentukan hubungan tekanan-aliran; kalau tidak linear, integrasi volume salah | Kalibrasi **volume**, bukan hanya tekanan; pakai tabung/sirip yang konsisten hasil cetak |
| **Integrasi aliran → volume** | Noise terintegrasi menjadi drift volume | Filter + baseline correction sebelum dan sesudah manuver |
| **Kriteria keberterimaan manuver** | Embusan harus memenuhi syarat teknis (durasi, plateau, reprodusibilitas); jika tidak, hasil tidak sah | Implementasikan pemeriksaan otomatis kualitas manuver dan tolak yang gagal |
| **Validasi biologis** | Butuh subjek sehat dan/atau pasien | Idealnya bandingkan dengan spirometer klinis di mitra; jika tidak ada, validasi terbatas pada akurasi volumetrik |
| **Klasifikasi alat medis** | Alat yang mengklaim diagnosis masuk kategori alat kesehatan | Posisikan sebagai **instrumen ukur/skrining non-diagnostik**, jangan mengklaim diagnosis |
| **Etika** | Melibatkan manusia | Izin etik + informed consent |

### 3.4 Abstrak (siap pakai, ~230 kata)

> Spirometri merupakan pemeriksaan fungsi paru yang paling luas dipakai dan menghasilkan parameter volume ekspirasi paksa detik pertama (FEV1), kapasitas vital paksa (FVC), serta rasionya, yang menurun pada gangguan obstruktif. Ketersediaan spirometer di fasilitas kesehatan tingkat pertama masih terbatas karena harga alat klinis yang tinggi, sementara alat periksa mandiri berbiaya rendah umumnya tidak memenuhi kriteria keberterimaan manuver sehingga tidak dapat dipakai untuk pengambilan keputusan. Penelitian ini merancang bangun spirometer portabel berbasis sensor tekanan diferensial dengan mikrokontroler, yang menghitung aliran, mengintegrasikannya menjadi volume, dan menyajikan kurva alir-volume serta nilai FEV1, FVC, dan rasionya. Rancangan mencakup pemeriksaan kualitas manuver otomatis yang menolak embusan yang tidak memenuhi syarat durasi dan reprodusibilitas. Validasi dilakukan dalam dua tahap: (1) kalibrasi volumetrik menggunakan injeksi volume udara terukur berulang untuk menetapkan linearitas dan galat; (2) uji kesesuaian hasil terhadap spirometer referensi pada subjek sukarela, apabila alat referensi tersedia di mitra. Penelitian dibatasi pada pengukuran dan pelaporan parameter, tidak menegakkan diagnosis, dan secara eksplisit melaporkan keterbatasan berupa belum tersedianya nilai prediksi populasi Indonesia. Luaran yang ditargetkan adalah prototipe terkalibrasi, prosedur kalibrasi yang dapat direplikasi, dan laporan karakterisasi galat pengukuran.

### 3.5 RAB (estimasi, wajib dicek ulang)

| Komponen | Fungsi | Estimasi |
|---|---|---|
| Sensor tekanan diferensial (mis. ±2–10 kPa, I2C/analog) | Elemen sensing aliran | Rp 250.000 |
| Mikrokontroler (ESP32/STM32, ADC baik) | Akuisisi & perhitungan | Rp 70.000 |
| Tampilan TFT/OLED | Kurva & nilai | Rp 110.000 |
| Modul SD/RTC | Log manuver | Rp 40.000 |
| Baterai + charger + regulator | Daya portabel | Rp 130.000 |
| **Suntikan 3 L / syringe kalibrasi** | **Ground truth volumetrik** | Rp 300.000 |
| Tabung/pneumotakograf + saringan + mouthpiece (pakai habis) | Jalur alir & higienitas | Rp 300.000 |
| Katup satu arah, selang, konektor | Rangkaian alir | Rp 120.000 |
| PCB, kabel, misc | Perakitan | Rp 90.000 |
| Enclosure + dudukan | Perakitan | Rp 100.000 |
| **TOTAL** | | **± Rp 1.510.000** |

Sisa ± Rp 1,5 juta untuk cadangan, mouthpiece tambahan, dan penggantian sensor bila rusak saat uji.

### 3.6 Referensi (semua perlu diverifikasi)

- ATS/ERS *Standardisation of Spirometry* (edisi terbaru, kriteria keberterimaan & reprodusibilitas) `[verifikasi]`
- ATS/ERS *Interpretive Strategies* (LLN, z-score, batas rasio) `[verifikasi]`
- Prinsip kalibrasi volumetrik spirometer dengan syringe `[verifikasi]`
- Panduan pelayanan spirometri di FKTP / Pedoman PPOK `[verifikasi]`
- Datasheet sensor tekanan diferensial (linearitas, offset, drift suhu)

### 3.7 Esensi

**Satu kalimat:** membangun instrumen yang mengubah tekanan menjadi volume secara terkalibrasi, lalu jujur menyatakan batas interpretasinya.

**Kekuatan:** kalibrasi volumetrik murah dan meyakinkan; nilai TA sangat jelas (karakterisasi galat + implementasi kriteria keberterimaan).

**Kelemahan:** **jangan pernah mengklaim diagnosis**. Jika di sidang Anda menyebut "mendeteksi asma/PPOK", penguji akan menanyakan nilai prediksi populasi dan Anda tidak punya. Posisikan sebagai **alat ukur**, bukan alat diagnosis. Risiko etik dan regulasi lebih tinggi daripada `IDEA-068`.

---

## 4. `IDEA-070` — Alat Uji Tarik Mini untuk Spesimen Cetak 3D

### 4.1 Judul kerja (3 varian)

1. **Rancang Bangun Alat Uji Tarik Mini Berbiaya Rendah Berbasis Load Cell dan Motor Stepper untuk Karakterisasi Kekuatan Spesimen Cetak 3D**
2. **TENSIMINI: Alat Uji Mekanik Portabel dengan Pengendalian Laju Regangan untuk Verifikasi Kualitas Filamen dan Parameter Cetak**
3. **Rancang Bangun Alat Uji Tarik Skala Laboratorium untuk Spesimen Polimer Cetak 3D dengan Validasi Silang terhadap Universal Testing Machine**

### 4.2 Latar belakang — mengapa mendesak

**Ini kandidat yang paling langsung mewarisi pola `pkmKC.txt`.** Di baris 13 korpus itu ada judul yang lolos dana: *"ALAT KARAKTERISASI CREEP POLIMER PADA TEGANGAN SEJATI KONSTAN BERBASIS INTERNET OF THINGS SEBAGAI SOLUSI PENGUJIAN LABORATORIUM YANG TERJANGKAU"*. Polanya sama persis: **instrumen pengujian laboratorium yang tidak terjangkau dijadikan terjangkau.**

Konteks masalah:
1. **Universal Testing Machine (UTM) berharga ratusan juta rupiah**, sehingga laboratorium kampus dan SMK teknik umumnya hanya punya satu dan sangat sibuk.
2. **Parameter pencetakan 3D (suhu nozzle, ketebalan lapisan, orientasi, penyangga) sangat memengaruhi kekuatan antarlapis**, tetapi mahasiswa umumnya hanya menilai hasil cetak secara visual ("kelihatan rapi"), bukan mekanis.
3. **Pengujian yang dilakukan mahasiswa biasanya hanya sekali jalan**, tanpa kontrol laju regangan, sehingga hasil antar-penelitian tidak bisa dibandingkan.

Yang membuat ini **layak TA**: Anda bukan hanya membuat alat, Anda **memakainya untuk menjawab pertanyaan rekayasa** — misalnya seberapa besar penurunan kekuatan tarik ketika orientasi lapisan diputar 45°, atau ketika filamen sudah menyerap air. Alat menjadi *instrumen* bagi pertanyaan, bukan tujuan akhir. Inilah struktur skripsi yang sehat.

### 4.3 Kesulitan teknis yang nyata

| Kesulitan | Mengapa sulit | Cara menanganinya |
|---|---|---|
| **Laju regangan konstan** | Kekuatan tarik bergantung pada laju pembebanan; UTM klinis mengontrol ini | Motor stepper + leadscrew + pengukuran perpindahan (encoder/dial indicator), bukan timer |
| **Kelurusan dan eksentrisitas** | Spesimen yang tidak sejajar menghasilkan momen lentur → kekuatan terbaca lebih rendah dari seharusnya | Cekam swa-sejajar (self-aligning), panduan rel, dan uji kalibrasi dengan batang kaku |
| **Kekakuan rangka** | Rangka yang lentur menyerap sebagian regangan; hasilnya bukan regangan spesimen | Rangka aluminium profil atau baja; ukur perpindahan **dekat spesimen** (extensometer sederhana), bukan di motor |
| **Backlash leadscrew** | Menimbulkan dead-band saat arah berbalik | Kompensasi backlash atau preload; kalibrasi perpindahan di kedua arah |
| **Pencengkeraman spesimen** | Spesimen polimer mudah slip atau hancur di grip | Grip bergerigi halus + torsi penjepit terkontrol; uji ulang sampai mode patah benar |
| **Bentuk spesimen** | Hasil hanya sebanding bila geometri sama | Cetak spesimen sesuai standar (mis. dog-bone sesuai ASTM D638) `[verifikasi]` |
| **Validasi silang** | Butuh UTM pembanding | Minimal: beban mati untuk gaya + dial indicator untuk perpindahan; ideal: UTM satu kali |

### 4.4 Abstrak (siap pakai, ~235 kata)

> Kekuatan mekanik komponen polimer hasil pencetakan 3D dipengaruhi kuat oleh parameter proses seperti suhu nosel, ketebalan lapisan, dan orientasi lapisan, namun penilaian kualitas cetak di lingkungan pendidikan umumnya masih dilakukan secara visual. Pengujian mekanik yang sah memerlukan mesin uji universal yang harganya tidak terjangkau bagi laboratorium kecil dan sekolah menengah kejuruan. Penelitian ini merancang bangun alat uji tarik mini berbiaya rendah yang terdiri atas rangka kaku, sistem pembebanan motor stepper dengan transmisi leadscrew, pengukuran gaya menggunakan load cell, dan pengukuran perpindahan yang ditempatkan dekat spesimen untuk mengurangi pengaruh kekakuan rangka. Alat dirancang untuk mempertahankan laju regangan yang terkendali dan mencatat kurva gaya-perpindahan hingga spesimen patah. Validasi dilakukan melalui kalibrasi gaya menggunakan beban mati bersertifikat, kalibrasi perpindahan menggunakan alat ukur panjang referensi, dan uji silang terhadap mesin uji universal yang tersedia di laboratorium kampus pada sejumlah spesimen pembanding. Sebagai studi kasus penerapan, alat digunakan untuk mengukur pengaruh orientasi lapisan terhadap kekuatan tarik spesimen dog-bone yang dicetak dari filamen yang sama. Luaran yang ditargetkan adalah prototipe terkalibrasi, prosedur kalibrasi, laporan karakterisasi galat, dan data kekuatan tarik sebagai fungsi orientasi lapisan. Penelitian dibatasi pada pembebanan tarik kuasi-statis dan tidak menggantikan fungsi mesin uji universal bersertifikat.

### 4.5 RAB (estimasi, wajib dicek ulang)

| Komponen | Fungsi | Estimasi |
|---|---|---|
| Load cell tipe S/beam 20–50 kg | Pengukur gaya | Rp 350.000 |
| Modul HX711 | Penguat + ADC | Rp 25.000 |
| Motor stepper NEMA 17 + driver | Pembebanan | Rp 250.000 |
| Leadscrew + nut + bearing + coupler | Transmisi linear | Rp 300.000 |
| Rangka aluminium profil + sambungan | Kekakuan struktur | Rp 450.000 |
| Dial indicator / encoder linear | Perpindahan dekat spesimen | Rp 180.000 |
| Mikrokontroler + tampilan + SD | Akuisisi & log | Rp 160.000 |
| Catu daya | Daya motor | Rp 130.000 |
| Grip/cekam + baut + aksesori | Pencengkeraman | Rp 150.000 |
| Anak timbangan kalibrasi M1/M2 | **Ground truth gaya** | Rp 250.000 |
| **TOTAL** | | **± Rp 2.245.000** |

Sisa ± Rp 750 ribu — tipis. Jika rangka dibuat dari baja bekas atau aluminium sisa bengkel, biaya bisa turun Rp 200–300 ribu.

### 4.6 Referensi (semua perlu diverifikasi)

- ASTM D638 — sifat tarik plastik (geometri spesimen, laju uji) `[verifikasi]`
- ASTM D2990 — creep dan uji beban konstan `[verifikasi]`
- ISO 527 — padanan uji tarik plastik `[verifikasi]`
- Literatur pengaruh parameter FDM terhadap kekuatan antarlapis `[verifikasi]`
- Prinsip kalibrasi load cell dengan beban mati `[verifikasi]`

### 4.7 Esensi

**Satu kalimat:** membangun mesin uji yang layak dipercaya dengan biaya seperseratus UTM, lalu memakainya untuk menjawab pertanyaan yang selama ini hanya bisa dijawab "kelihatannya kuat".

**Kekuatan:** paling dekat dengan pola `pkmKC.txt` yang sudah lolos dana; pertanyaan rekayasa jelas; data hasil bisa langsung jadi grafik di skripsi.

**Kelemahan:** **biaya paling dekat dengan plafon** dan komponen mekanik paling banyak. Kalau rangka tidak kaku, seluruh data bisa dipertanyakan. Butuh akses bengkel/las atau minimal bor dan pemotong aluminium. Ini kandidat dengan **risiko pengerjaan tertinggi** meski nilainya tinggi.

---

## 5. `IDEA-071` — Klorofilmeter Optik Dua Panjang Gelombang

### 5.1 Judul kerja (3 varian)

1. **Rancang Bangun Klorofilmeter Optik Dua Panjang Gelombang Berbiaya Rendah dengan Kompensasi Hamburan untuk Estimasi Indeks Klorofil Daun**
2. **LEAFSCAN: Alat Ukur Indeks Klorofil Non-Destruktif Berbasis Absorpsi Merah dan Referensi Inframerah Dekat untuk Pemantauan Status Nitrogen Tanaman**
3. **Rancang Bangun Alat Ukur Klorofil Non-Destruktif dan Kalibrasi Spesifik Komoditas terhadap Metode Ekstraksi Laboratorium**

### 5.2 Latar belakang — mengapa mendesak

Kadar klorofil daun berkorelasi dengan status nitrogen tanaman, sehingga pemantauan klorofil dapat dipakai untuk menyesuaikan pemupukan. Pemantauan yang ada di lapangan bergantung pada:
1. **Penilaian visual warna daun** (bagan warna) yang sangat subjektif dan bergantung pada persepsi pengamat serta pencahayaan.
2. **Klorofilmeter komersial** yang harganya tidak terjangkau bagi petani maupun sekolah/balai penyuluhan, dan **kalibrasinya melekat pada merek** sehingga angkanya berupa indeks relatif, bukan kadar klorofil absolut.

Masalah teknis inti yang harus diselesaikan dengan benar: **daun bukan larutan**. Cahaya yang terukur dipengaruhi ketebalan daun, kandungan air, dan hamburan jaringan — bukan hanya klorofil. Karena itu alat harus memakai **panjang gelombang referensi** di inframerah dekat, yang tidak diserap klorofil, untuk mengoreksi pengaruh ketebalan dan hamburan. Inilah alasan desain dua panjang gelombang, dan inilah yang membedakan rancangan yang benar dari sekadar "fotodioda + LED".

Yang membuat ini **layak TA**: Anda dapat **membangun kurva kalibrasi sendiri** dengan mengukur indeks optik lalu mengekstraksi klorofil daun yang sama di laboratorium. Itu adalah pekerjaan ilmiah yang jelas, bukan sekadar merakit.

### 5.3 Kesulitan teknis yang nyata

| Kesulitan | Mengapa sulit | Cara menanganinya |
|---|---|---|
| **Hamburan jaringan** | Ketebalan daun berbeda-beda; tanpa referensi, dua daun dengan klorofil sama bisa terbaca berbeda | Wajib panjang gelombang referensi NIR + rasio, bukan absorpsi tunggal |
| **Geometri optik** | Jarak LED-fotodioda dan posisi klip menentukan jalur optik | Klip mekanis yang memaksa posisi daun tetap; jangan diubah antar-pengukuran |
| **Cahaya ambient** | Sinar matahari masuk ke ruang ukur dan merusak pembacaan | Ruang ukur tertutup + modulasi/penguncian fasa (lock-in) atau kompensasi gelap |
| **Kalibrasi** | Instrumen optik seperti ini **tidak punya kalibrasi fisik absolut**; kalibrasi bersifat empiris terhadap metode acuan | Kurva kalibrasi per komoditas terhadap ekstraksi (mis. metode Arnon dengan pelarut) `[verifikasi]` |
| **Ekstraksi klorofil** | Butuh pelarut, sentrifugasi/kalibrasi, dan spektrofotometer | Butuh akses lab; ini titik kritis biaya dan waktu |
| **Variasi biologis** | Daun berbeda umur dan posisi | Protokol pengambilan sampel yang ketat; jumlah ulangan memadai |
| **Klaim** | Mudah tergoda mengklaim "mengukur nitrogen" | Batasi pada **indeks klorofil relatif** dan korelasinya, bukan rekomendasi pupuk |

### 5.4 Abstrak (siap pakai, ~235 kata)

> Status nitrogen tanaman dapat dipantau secara tidak langsung melalui kadar klorofil daun, namun penilaian di lapangan masih bergantung pada pengamatan warna yang subjektif atau pada klorofilmeter komersial yang harganya tidak terjangkau bagi petani dan balai penyuluhan. Penelitian ini merancang bangun klorofilmeter optik berbiaya rendah yang menggunakan dua panjang gelombang: satu di daerah absorpsi klorofil dan satu di daerah inframerah dekat sebagai referensi untuk mengoreksi pengaruh ketebalan dan hamburan jaringan daun. Alat terdiri atas sumber cahaya, fotodetektor, klip pengukur yang mempertahankan geometri optik, rangkaian penguat, dan mikrokontroler yang menghitung indeks berdasarkan rasio kedua kanal serta mengompensasi cahaya sekitar. Pengukuran dilakukan secara non-destruktif pada daun utuh. Validasi dilakukan dengan mengekstraksi klorofil dari daun yang sama menggunakan pelarut dan mengukur absorbansinya dengan spektrofotometer sebagai acuan, kemudian menetapkan persamaan kalibrasi dan koefisien determinasi antara indeks alat dan kadar klorofil hasil ekstraksi. Penelitian juga mengevaluasi kestabilan pembacaan terhadap variasi posisi daun dan pencahayaan ruang. Penelitian dibatasi pada estimasi indeks klorofil relatif dan korelasinya terhadap kadar hasil ekstraksi pada komoditas yang diuji, serta tidak menyimpulkan dosis pemupukan nitrogen. Luaran yang ditargetkan adalah prototipe, kurva kalibrasi spesifik komoditas, dan laporan karakterisasi galat serta keterbatasan alat.

### 5.5 RAB (estimasi, wajib dicek ulang)

| Komponen | Fungsi | Estimasi |
|---|---|---|
| LED 660 nm & 850/940 nm (pasangan) | Sumber dua panjang gelombang | Rp 60.000 |
| Fotodioda + filter optik | Detektor | Rp 120.000 |
| Penguat transimpedansi + ADC eksternal | Pembacaan presisi | Rp 110.000 |
| Mikrokontroler + tampilan OLED | Akuisisi & tampilan | Rp 120.000 |
| Klip mekanik (cetak 3D + pegas) | Geometri optik tetap | Rp 100.000 |
| Ruang ukur & penutup cahaya | Menolak cahaya ambient | Rp 80.000 |
| Baterai + regulator | Daya portabel | Rp 120.000 |
| Bahan habis: pelarut, kuvet, pipet, sarung tangan | Ekstraksi klorofil | Rp 400.000 |
| **Akses spektrofotometer & sentrifugasi** | Acuan kalibrasi | (pinjam lab — Rp 0) |
| PCB, kabel, konektor, misc | Perakitan | Rp 100.000 |
| Cadangan komponen optik | Risiko rusak | Rp 200.000 |
| **TOTAL** | | **± Rp 1.410.000** |

Jika spektrofotometer tidak tersedia dan harus menyewa laboratorium luar, biaya bisa naik signifikan — **ini risiko anggaran terbesar pada kandidat ini**.

### 5.6 Referensi (semua perlu diverifikasi)

- Metode ekstraksi dan penetapan klorofil (mis. Arnon; atau metode pelarut DMSO) `[verifikasi]`
- Literatur klorofilmeter dua panjang gelombang dan indeks relatif `[verifikasi]`
- Literatur korelasi indeks klorofil dengan status nitrogen pada komoditas terkait `[verifikasi]`
- Prinsip penguat transimpedansi dan lock-in detection `[verifikasi]`
- Datasheet LED dan fotodioda (spektrum emisi/respons)

### 5.7 Esensi

**Satu kalimat:** membuat alat ukur optik yang murah, lalu jujur menetapkan bahwa alat itu hanya bermakna setelah dikalibrasi terhadap laboratorium.

**Kekuatan:** topik pertanian presisi sangat relevan secara nasional; ada jalur publikasi; hasilnya bisa dipakai balai penyuluhan.

**Kelemahan:** **ketergantungan pada laboratorium** (spektrofotometer + pelarut) adalah titik mati. Jika lab tidak bisa diakses, validasi tidak jalan dan TA berhenti di "alat menyala". Pastikan akses lab **sebelum** memilih judul ini.

---

## 6. `IDEA-072` — Rig Uji Efisiensi Termal Kompor Biomassa (Water Boiling Test)

### 6.1 Judul kerja (3 varian)

1. **Rancang Bangun Rig Uji Kinerja Termal Kompor Biomassa Rumah Tangga Berbasis Neraca Massa dan Energi untuk Pengukuran Efisiensi dan Emisi Partikulat Secara Terukur**
2. **COOKBENCH: Perangkat Uji Standar untuk Menilai Efisiensi Termal dan Konsumsi Bahan Bakar Kompor Sekam/Kayu pada Skala Rumah Tangga**
3. **Rancang Bangun Alat Uji Water Boiling Test Otomatis Berbasis Pengukuran Massa Bahan Bakar dan Suhu Air untuk Penilaian Kompor Biomassa**

### 6.2 Latar belakang — mengapa mendesak

Rumah tangga di banyak daerah masih memasak dengan kompor biomassa (kayu, sekam, tongkol) atau gasifier sederhana. Dua persoalan yang selalu muncul saat program pengabdian atau PKM-M/KC mengusulkan perbaikan kompor:

1. **Tidak ada angka.** Klaim "kompor ini lebih hemat" atau "lebih efisien" tidak didukung pengukuran, sehingga tidak dapat dibandingkan antar-rancangan maupun antar-tim.
2. **Pengujian manual tidak dapat diulang.** Menakar bahan bakar dengan tangan, mengaduk, dan membaca termometer menghasilkan data yang berbeda tiap kali. Akibatnya kesimpulan bergantung pada siapa yang mengetes.

Water Boiling Test (WBT) adalah prosedur uji baku yang sudah dipakai luas untuk menilai kinerja kompor biomassa, tetapi pelaksanaannya masih manual dan memakan waktu. **Yang belum terjangkau adalah rig yang mengotomatisasi pencatatan massa bahan bakar, massa air, dan suhu.**

Yang membuat ini **layak TA**: kandidat ini punya **ground truth paling murah dan paling mandiri** dari kelima ide — neraca dan termometer. Tidak perlu laboratorium khusus, tidak perlu subjek manusia, tidak perlu etik, dan tidak perlu spektrofotometer. Seluruh eksperimen dapat dikerjakan di bengkel/laboratorium kampus. Ini adalah kandidat dengan **rasio "bisa dikerjakan" terhadap "risiko gagal" yang paling baik**.

### 6.3 Kesulitan teknis yang nyata

| Kesulitan | Mengapa sulit | Cara menanganinya |
|---|---|---|
| **Bahan bakar heterogen** | Kadar air dan ukuran sekam/kayu berbeda tiap batch → efisiensi tampak berbeda padahal kompor sama | Ukur dan laporkan kadar air bahan bakar (oven/neraca) sebagai kovariat; jangan abaikan |
| **Kehilangan massa saat pembakaran** | Menimbang bahan bakar sambil dibakar tidak mungkin tanpa timbangan yang tahan panas | Timbang sebelum/sesudah + timbang abu; atau timbangan di luar kotak api |
| **Keseragaman pembacaan suhu** | Satu titik suhu tidak mewakili panci | Beberapa titik (+ pengaduk tetap) atau log suhu kontinu dan laporkan sebaran |
| **Kehilangan panas ke lingkungan** | Radiasi & konveksi tidak terhitung | Batasi kesimpulan pada **efisiensi sistem** (bahan bakar → air), bukan efisiensi pembakaran |
| **Emisi partikulat** | Sensor partikulat murah tidak selektif terhadap asap dapur | Jika ditambahkan, gunakan hanya sebagai indikator relatif dan sebutkan batasannya; jangan klaim konsentrasi absolut |
| **Keamanan** | Api terbuka di dalam ruang uji | Rig tahan panas, ventilasi, APD, dan prosedur pemadaman |
| **Definisi efisiensi** | Ada beberapa definisi (efisiensi termal, konsumsi spesifik) | Pilih satu definisi, tulis rumusnya, dan pakai konsisten |

### 6.4 Abstrak (siap pakai, ~230 kata)

> Sebagian rumah tangga masih memanfaatkan kompor biomassa dan gasifier sederhana untuk kebutuhan memasak, namun klaim peningkatan efisiensi pada rancangan kompor umumnya tidak disertai pengukuran yang dapat diulang. Pengujian water boiling test yang menjadi prosedur baku masih dilakukan secara manual sehingga hasilnya bergantung pada pelaksana dan sulit dibandingkan antar-rancangan. Penelitian ini merancang bangun rig uji kinerja termal kompor biomassa yang mengotomatisasi pencatatan massa bahan bakar, massa air, dan suhu air secara berkala, sehingga efisiensi termal dan konsumsi bahan bakar spesifik dapat dihitung dari neraca massa dan energi. Rig terdiri atas dudukan panci dengan titik pengukuran suhu, penimbang bahan bakar dan air, unit akuisisi data, serta antarmuka pencatatan. Prosedur uji mengikuti tahapan water boiling test yang disesuaikan untuk otomatisasi, dengan pengukuran kadar air bahan bakar sebagai variabel kendali. Validasi dilakukan dengan menguji kompor yang sama berulang kali untuk menetapkan keterulangan hasil, membandingkan dua kompor berbeda untuk memastikan alat mampu membedakan kinerja, dan memeriksa neraca energi melalui selisih panas masuk dan panas yang diserap air serta kehilangan yang terukur. Penelitian dibatasi pada kinerja termal skala rumah tangga dan tidak menyimpulkan kualitas udara ruang atau dampak kesehatan. Luaran yang ditargetkan adalah prototipe rig, prosedur uji yang dapat direplikasi, dan laporan keterulangan serta ketidakpastian pengukuran.

### 6.5 RAB (estimasi, wajib dicek ulang)

| Komponen | Fungsi | Estimasi |
|---|---|---|
| Timbangan digital 5 kg resolusi 1 g (2 unit) | Massa bahan bakar & air | Rp 300.000 |
| Termokopel tipe K + modul MAX31855 (3–4 titik) | Profil suhu | Rp 300.000 |
| Mikrokontroler + logger SD + RTC | Akuisisi data | Rp 140.000 |
| Tampilan LCD/OLED | Monitoring | Rp 80.000 |
| Rangka dudukan kompor & panci (besi/aluminium) | Struktur tahan panas | Rp 350.000 |
| Panci uji standar + penutup + pengaduk | Wadah uji | Rp 150.000 |
| Perisai panas & isolasi | Keselamatan & konsistensi | Rp 100.000 |
| Kabel tahan panas, konektor, misc | Perakitan | Rp 80.000 |
| APD & alat pemadam | Keselamatan wajib | Rp 110.000 |
| **TOTAL** | | **± Rp 1.610.000** |

Sisa ± Rp 1,4 juta — cukup untuk bahan bakar uji, penggantian termokopel, dan **satu oven/neraca analitik pinjaman** untuk mengukur kadar air bahan bakar (jika tidak ada, biaya naik).

### 6.6 Referensi (semua perlu diverifikasi)

- Water Boiling Test (WBT) — prosedur uji kinerja kompor biomassa `[verifikasi]`
- ISO 19867-1 — harmonized laboratory test protocols untuk kompor masak `[verifikasi]`
- Prinsip neraca massa dan energi pada sistem pembakaran biomassa `[verifikasi]`
- Metode penetapan kadar air bahan bakar biomassa `[verifikasi]`
- Standar keselamatan kerja panas/api di laboratorium `[verifikasi]`

### 6.7 Esensi

**Satu kalimat:** membuat alat ukur yang mengubah perdebatan "kompor ini lebih hemat" menjadi angka efisiensi yang bisa diulang siapa pun.

**Kekuatan:** **paling mandiri** — tidak butuh lab khusus, subjek manusia, etik, atau spektrofotometer. Ground truth paling murah (neraca + termometer). Sangat cocok jika Anda ingin TA yang selesai tepat waktu. Relevan dengan isu energi rumah tangga dan kualitas udara dapur.

**Kelemahan:** **kebaruan paling rendah** dari kelima kandidat, dan lebih mudah dinilai "sekadar alat ukur". Nilai TA harus datang dari **studi keterulangan dan ketidakpastian**, bukan dari alatnya. Risiko keselamatan api terbuka juga harus dikelola serius. Jika Anda ingin TA yang terasa "teknologi", ini bukan pilihan pertama.

---

## 7. Perbandingan dan Jawaban "Bisa Dilakukan atau Tidak"

### 7.0 `IDEA-073` — Stasiun Skrining Tiga Komponen Fungsional AWGS (alternatif yang lebih kuat untuk PKM-KC)

**Mengapa ini muncul:** dari data yang diperoleh, ternyata **kekuatan genggam saja bukan novel.** Camry sudah r=0,97–0,99 terhadap Jamar dan harganya ratusan ribu. Klaim "membuat dinamometer murah" akan gugur dengan pola `MISTAKE-002`. Yang belum ada adalah **satu perangkat yang menjalankan tiga uji AWGS secara konsisten sekaligus**, dengan hasil tercatat dan tidak bergantung pada stopwatch manusia.

**Tiga komponen yang diwajibkan AWGS 2019** (dari abstrak Chen dkk., JAMDA 2020):
1. Kekuatan genggam <28 kg (pria) / <18 kg (wanita).
2. Uji berdiri-duduk 5 kali **≥12 detik**.
3. Uji jalan 6 meter **<1,0 m/s**.

**Judul (16 kata):**
> **Rancang Bangun Stasiun Skrining Tiga Komponen Sarkopenia Berbasis Sensor untuk Lansia di Posyandu**

**Apa alatnya — cara kerjanya.**
Satu unit portabel berisi:
- **Genggaman:** load cell + HX711 + pegangan disetel (seperti `IDEA-068`).
- **Berdiri-duduk:** alas duduk dengan sensor beban (load cell) yang mendeteksi saat beban tubuh meninggalkan kursi dan kembali; waktu 5 siklus dihitung otomatis, bukan dengan stopwatch.
- **Jalan 6 meter:** dua pasang sensor penghalang inframerah (atau ultrasonik) di titik start dan finish pada lintasan 6 m; waktu tempuh dihitung otomatis.
- **Satu pengendali** (ESP32) yang menyatukan ketiga hasil, menampilkan keputusan "perlu rujukan / tidak" berdasarkan ambang AWGS, dan menyimpan log berstempel waktu.

**Mengapa ini lebih kuat daripada dinamometer saja:**
1. **Novelty nyata.** Tidak ada produk komersial yang menggabungkan ketiganya; yang ada alat terpisah (dinamometer, stopwatch, meteran).
2. **Menjawab masalah yang sudah terbukti.** AWGS 2019 mengharuskan tiga uji, tetapi di posyandu hanya ada tensimeter, timbangan, dan pengukur tinggi. Ketiga uji itu umumnya tidak dilakukan.
3. **Menghilangkan sumber galat manusia.** Stopwatch reaksi manusia ±0,1–0,2 detik; pada ambang 12 detik itu sekitar 1–2% — tidak fatal, tetapi pada uji jalan 6 m dengan ambang 1,0 m/s, galat reaksi bisa mengubah keputusan pada kasus batas.
4. **Tetap murah.** Ketiga sensor memakai basis yang sama (load cell, IR, ESP32).

**Estimasi biaya komponen:**

| Komponen | Fungsi | Estimasi |
|---|---|---|
| 2× load cell 50 kg (genggam + alas kursi) | Gaya genggam & beban duduk | Rp 700.000 |
| 2× modul HX711 | Penguat ADC | Rp 50.000 |
| Sensor penghalang IR/ultrasonik (2 pasang) | Start/finish 6 m | Rp 240.000 |
| ESP32 + tampilan + SD/RTC | Pengendali & log | Rp 260.000 |
| Baterai + regulator | Daya portabel | Rp 130.000 |
| Mekanik: pegangan disetel, alas kursi, tripod sensor | Struktur | Rp 400.000 |
| Anak timbangan M1/M2 | **Ground truth** | Rp 250.000 |
| PCB, kabel, misc | Perakitan | Rp 90.000 |
| **TOTAL** | | **± Rp 2.120.000** |

Masih di bawah plafon Rp 3 juta, dan **setiap item < Rp 1.000.000** (sesuai aturan RAB PKM poin 3).

**Validasi (ground truth murah semua):**
- Genggaman: beban mati bersertifikat.
- Waktu: stopwatch video 60 fps sebagai pembanding (video memungkinkan penentuan frame, jauh lebih akurat daripada stopwatch manual).
- Jarak: meteran terkalibrasi.
- Uji kesepakatan: Bland–Altman antara alat dan pengukuran manual dua pengamat.

**Kelemahan yang harus diakui:**
- Cakupan lebih lebar = risiko pengerjaan lebih tinggi. Jika waktu terbatas, kerjakan genggaman + satu uji waktu lebih dulu.
- Sensor IR pada lintasan 6 m rawan salah picu (kaki, bayangan, orang lewat) → butuh logika debounce dan penempatan tinggi yang tepat.
- Tetap bukan alat diagnostik; hanya menjalankan uji sesuai kriteria.

**Vonis:** **ini kandidat PKM-KC yang lebih kuat daripada `IDEA-068`**, karena novelty-nya jelas dan tidak bertabrakan dengan produk murah yang sudah ada. Untuk skripsi, `IDEA-068` lebih aman karena ruang lingkupnya lebih sempit.

---

### 7.0b Uji Ulang Kritis: Apakah "Belum Ada" Itu Benar? (Saya Salah Sebagian)

Pengguna bertanya: *"kenapa harus IDEA-073? memang sebelumnya tidak ada benar-benar?"* Saya telusuri, dan **klaim saya sebelumnya terlalu kuat.** Ini koreksinya.

**Klaim lama saya (SALAH jika dibiarkan):** "tidak ada produk komersial yang menggabungkan ketiganya."

**Fakta dari pencarian:** sistem instrumentasi untuk uji berdiri-duduk **sudah ada dan sudah tervalidasi**:

| Yang sudah ada | Bukti | Batasannya |
|---|---|---|
| Kamera kedalaman (depth camera) untuk FTSS otomatis | Validitas konkuren **r = 0,813** vs terapis tersamar; reliabilitas baik–sangat baik (DOI `10.1177/09287329261445778`) | Butuh laptop + kamera + operator; bukan untuk posyandu |
| Markerless motion capture 2D RGB untuk skor otomatis (termasuk 5× sit-to-stand) | ICC **0,781–0,972** (DOI `10.3791/73504`) | Butuh kamera + komputasi |
| Platform instrumentasi multi-modal (keseimbangan, gait, sit-to-stand, reaction time) | 83 lansia komunitas (DOI `10.3390/geriatrics11060158`) | Perangkat riset, mahal |
| Estimasi torsi sendi kamera (MAISE) | Berkorelasi dengan grip, gait speed, chair-stand time (DOI `10.1186/s12984-026-01962-3`) | Pasif, riset |
| IMU untuk transisi postural | Tinjauan 35 studi (DOI `10.3390/s26216808`) | Protokol belum terstandar |

**Kesimpulan koreksi:** yang **belum** ada bukanlah "perangkat yang menjalankan tiga uji", melainkan **perangkat tiga-uji yang (a) tanpa kamera, (b) tanpa laptop, (c) berbiaya di bawah ~Rp 2,5 juta, (d) dioperasikan kader tanpa pelatihan panjang, dan (e) tervalidasi khusus terhadap protokol AWGS 2019.** Itu **lebih sempit** daripada yang saya klaim. Saya harus mengakuinya.

---

### 7.0c Akar Masalah Sesungguhnya: Perangkat Bukan Hambatan Utama

Ini bagian terpenting, dan **melemahkan kedua ide sekaligus**.

**Rantai masalah yang sebenarnya, dengan bukti:**

1. **Sarkopenia underdiagnosis** — prevalensi tinggi (51,1%, 45,5%, 41,4%) tetapi tidak terdeteksi.
2. **Rekomendasi skrining sudah ada** — AWGS 2019 menyediakan algoritma komunitas dengan tiga uji.
3. **Kepatuhan dokter rendah** — survei 353 dokter: hanya **39,1%** mau melakukan skrining sarkopenia meskipun rekomendasinya kuat. Hambatan yang dilaporkan: **biaya dan kurangnya pengetahuan** (DOI `10.47895/amp.v60i15.13689`).
4. **Hambatan sistemik teridentifikasi** — alat, pembiayaan, tenaga kerja, budaya, kepatuhan (DOI `10.3389/fpubh.2026.1913349`).
5. **Di posyandu** — hanya tensimeter, timbangan, pengukur tinggi; kader bukan tenaga kesehatan terlatih.

**Implikasi yang harus diterima:**

> **Hambatan terbesar adalah pengetahuan dan alur kerja, bukan ketiadaan alat.** Menambah satu alat baru **tidak menyelesaikan** hambatan "kurang pengetahuan" — dan hambatan itu dilaporkan sebagai salah satu dari dua hambatan utama.

Inilah kelemahan fundamental `IDEA-068` **dan** `IDEA-073`: keduanya menjawab hambatan yang **bukan** hambatan nomor satu. Sebuah alat baru hanya bermakna jika **alat itu sendiri mengurangi beban pengetahuan** — yaitu jika ia mengeluarkan keputusan, bukan angka mentah.

**Satu-satunya framing yang masih bisa dipertahankan untuk `IDEA-073`:**

> Alat bukan menjual "sensor", melainkan **menjual keputusan**. Kader tidak perlu tahu ambang 28 kg atau 12 detik — alat yang memutuskan "perlu rujukan / tidak" dan mencetak alasannya. Ditambah **waktu terukur otomatis** yang menghilangkan variabilitas stopwatch manusia, dan **tanpa kamera** sehingga diterima di posyandu (privasi lansia).

Dengan framing itu, `IDEA-073` menyentuh **dua** hambatan (alat **dan** pengetahuan), sementara `IDEA-068` hanya menyentuh satu (alat). **Itulah alasan sesungguhnya memilih 073, bukan karena "belum ada".**

---

### 7.0d Jawaban Ringkas: Kenapa 073, dan Apa Akar Masalahnya

**Kenapa 073, bukan 068:**
- `IDEA-068` = satu besaran (genggaman). Alat murah untuk besaran itu **sudah terbukti akurat** (Camry r=0,97–0,99). Novelty hampir nol.
- `IDEA-073` = tiga besaran yang **diwajibkan** AWGS, digabung dalam satu alur dengan keputusan otomatis. Novelty lebih tinggi **dan** menyentuh hambatan pengetahuan.
- `IDEA-073` tetap tidak menyentuh hambatan "kurang pengetahuan" secara penuh — tidak ada alat yang bisa.

**Akar masalah, satu paragraf:**

> Skrining sarkopenia tidak berjalan di Indonesia bukan karena tidak ada alat ukur — alat murah sudah ada dan sudah akurat — melainkan karena **tiga hal sekaligus**: (1) ambang batasnya masih diperdebatkan (28/18 vs 21,15/14,34 kg), (2) **hanya 39,1% dokter mau melakukan skrining**, dengan hambatan utama biaya dan kurangnya pengetahuan, dan (3) di posyandu tidak ada alat, tidak ada waktu, dan kader tidak terlatih menjalankan tiga uji AWGS. Alat baru hanya bernilai bila ia mengurangi **beban pengetahuan** (mengeluarkan keputusan, bukan angka) dan **beban waktu** (mengukur otomatis, bukan stopwatch). Itulah batas yang harus dijawab `IDEA-073`, dan itulah batas yang harus diuji — bukan sekadar "sensor menyala".

**Yang akan menggugurkan 073 secara jujur:**
- Jika penguji bertanya "apa bedanya dengan depth-camera FTSS yang sudah r=0,813?" dan jawabannya hanya "lebih murah" → gugur (`SOLUTION_FAILURE`, pola `MISTAKE-002`).
- Jawaban yang bertahan: "tanpa kamera (privasi), tanpa laptop (biaya & operasi), keputusan otomatis (beban pengetahuan), dan kalibrasi lapangan tertelusur." **Empat hal itu harus dibuktikan, bukan diklaim.**

---

### 7.1 Matriks risiko

| Kriteria | 068 Grip | 069 Spiro | 070 Tarik | 071 Klorofil | 072 WBT |
|---|---|---|---|---|---|
| Biaya komponen (est.) | 1,26 jt | 1,51 jt | **2,24 jt** | 1,41 jt | 1,61 jt |
| Sisa plafon 3 jt | **1,74 jt** | 1,49 jt | **0,76 jt** | 1,59 jt | 1,39 jt |
| Butuh lab khusus | Tidak | **Ya (spirometer pembanding)** | Ya (UTM, sekali) | **Ya (spektrofotometer)** | **Tidak** |
| Butuh subjek manusia + etik | **Ya** | **Ya** | Tidak | Tidak | Tidak |
| Butuh bengkel/mekanik | Ringan | Sedang (cetak) | **Berat** | Ringan | Sedang |
| Risiko gagal teknis | Rendah | Sedang | **Sedang-tinggi** | Sedang | Rendah |
| Nilai kebaruan | Rendah | Sedang | Sedang | **Sedang-tinggi** | **Rendah** |
| Kemudahan dapat pembimbing | Tinggi | Sedang | Sedang | Sedang | Tinggi |
| Kesesuaian "pola pkmKC" | Sedang | Sedang | **Tinggi** | Sedang | Sedang |

### 7.2 Vonis jujur per kandidat

**`IDEA-068` — BISA, paling aman.** Selesai dalam waktu TA normal. Yang harus Anda terima: kebaruannya rendah, jadi nilai skripsi bergantung pada **kualitas kalibrasi dan uji reliabilitas**. Jika pembimbing menuntut novelty, ini akan terasa kurang.

**`IDEA-069` — BISA, dengan satu syarat mati.** Syarat itu adalah: **apakah ada spirometer referensi yang bisa diakses?** Jika tidak ada, Anda hanya bisa memvalidasi secara volumetrik (akurasi volume), dan itu masih sah — tetapi klaim "sesuai alat klinis" harus dicabut. Tanpa laboratorium, judul ini masih bisa dikerjakan, tetapi akan lebih tipis.

**`IDEA-070` — BISA, tetapi paling berat dikerjakan.** Nilai tertinggi jika berhasil. Namun ada dua syarat mati: **akses bengkel/rangka kaku** dan **satu kali akses UTM**. Jika rangka tidak kaku, seluruh kurva gaya-perpindahan dipertanyakan dan sidang akan menyerang di titik itu. Jangan pilih ini jika Anda tidak punya akses mekanik.

**`IDEA-071` — BISA, dengan risiko mati di laboratorium.** Alatnya mudah dibuat (biaya komponen rendah), tetapi **validasinya bergantung total pada spektrofotometer dan pelarut**. Ini adalah kasus di mana alat 2 minggu selesai, lalu penelitian berhenti 3 bulan menunggu lab. **Tanyakan akses lab dulu, baru pilih.**

**`IDEA-072` — BISA, paling mandiri, kebaruan paling rendah.** Tidak butuh apa pun selain bengkel, neraca, dan termometer. Jika tujuan Anda adalah **selesai tepat waktu dengan data yang bersih**, ini pilihan paling rasional. Jika tujuan Anda **judul yang terdengar inovatif**, ini yang paling lemah.

### 7.3 Rekomendasi

- **Ingin aman dan cepat lulus:** `IDEA-072` atau `IDEA-068`.
- **Ingin nilai tinggi dan siap kerja mekanik:** `IDEA-070`.
- **Ingin seimbang, dan yakin ada akses lab:** `IDEA-071`.
- **Ingin topik kesehatan tetapi tidak mau terlalu banyak subjek:** `IDEA-069`.

**Rekomendasi saya secara pribadi:** `IDEA-068` untuk kepastian, atau `IDEA-070` jika Anda punya akses bengkel. Keduanya punya ground truth keras, keduanya bisa diuji berulang, dan keduanya tidak bergantung pada algoritma yang sulit dibuktikan.

---

## 8. Yang Akan Menggugurkan Tiap Kandidat (jujur)

| ID | Kondisi yang membuat judul ini harus diganti |
|---|---|
| 068 | Tidak ada akses subjek lansia / izin etik tidak keluar; atau pembimbing menolak novelty rendah |
| 069 | Tidak ada spirometer referensi **dan** pembimbing menuntut perbandingan klinis |
| 070 | Tidak ada bengkel/rangka kaku; atau tidak ada akses UTM sama sekali sehingga tidak ada validasi silang |
| 071 | Tidak ada akses spektrofotometer; atau tidak ada izin penggunaan pelarut |
| 072 | Tidak ada ruang uji berventilasi aman untuk api terbuka; atau pembimbing menolak kebaruan rendah |

**Jika satu dari kondisi di atas terjadi, jangan memaksakan judul.** Ganti kandidat, bukan mengubah klaim.

---

## 9. Kepatuhan pada Aturan Repositori

- Kelima ide dicatat sebagai `IDEA-068`–`072` dengan status **`DRAFT`**, `Iteration: 0/3`, `Sync_State: SYNCED`.
- **Gate 2 (dedup) sudah dijalankan:** tidak ada entri setara pada masalah, objek lapangan, dan nilai tambah di `MEMORY.md` maupun `MISTAKES.md`. `IDEA-015` (konduktivitas air), `IDEA-017` (pencahayaan), `IDEA-024` (turbidimeter), `IDEA-026` (baterai) semuanya berbeda objek dan besaran ukur.
- **Tidak ada penabrak `Anti-Pattern` aktif:** tidak ada kandidat yang menyasar pengguna tanpa anggaran (`MISTAKE-008`), dan tidak ada kandidat yang bersaing dengan kit edukasi murah tanpa celah teknis (`MISTAKE-002`).
- **Belum ada 4 Tes Kegagalan penuh.** Status tetap `DRAFT` sampai evaluasi dilakukan.
- **Semua standar bertanda `[verifikasi]`** belum dibaca teksnya di sesi ini.
- **Semua harga adalah estimasi**, bukan hasil pengecekan toko.

---

## 10. `IDEA-075` — Pemantauan Penyimpanan Hermetik dengan Sinyal CO2

### 10.1 Mengapa kandidat ini berbeda

Saya berhenti memakai aturan **"saya tidak menemukan yang serupa, jadi ini celah."** Aturan itu yang membuat 068–073 gugur. Untuk kandidat ini, celahnya **disebutkan oleh sumbernya sendiri**.

Sebuah tinjauan sistem pemantauan gabah dalam atmosfer termodifikasi **menyatakan secara eksplisit adanya celah praktis untuk kantong hermetik yang diperkaya CO2** (DOI `10.1016/j.heliyon.2025.e42347`). Jadi bukan saya yang menyimpulkan celah itu — sumbernya yang menyatakan.

### 10.2 Latar belakang

Penyimpanan hermetik (kantong plastik multilapis kedap) memperpanjang masa simpan gabah dengan menekan kadar oksigen dan menaikkan kadar CO2 akibat respirasi serangga dan biji. Dalam praktiknya:

1. **Kantong bocor sangat umum**, dan kebocoran kecil tidak terlihat dari luar.
2. **Tanda kegagalan yang paling murah adalah CO2** — bila kadar CO2 tidak naik sebagaimana mestinya, kantong atau segelnya gagal.
3. Namun **belum ada sistem pemantauan CO2 berbiaya rendah yang praktis untuk kantong hermetik** — persis celah yang dinyatakan tinjauan di atas.

### 10.3 Perbedaan dari ide gabah yang sudah gagal

**Ini penting, karena `IDEA-048` sudah gagal dengan `MISTAKE-008`.** Perbedaannya bersifat mendasar, bukan kosmetik:

| Aspek | `IDEA-048` (gagal) | `IDEA-075` (baru) |
|---|---|---|
| Pengguna | Petani kecil perorangan | **Pengelola gudang/koperasi/BULOG penyimpanan** |
| Anggaran | Tidak punya | Punya anggaran operasional penyimpanan |
| Keputusan | Tidak berwenang | **Berwenang** menghentikan pemakaian kantong, menjemur ulang, mengganti |
| Nilai | Menggantikan penjemuran gratis | **Deteksi kegagalan yang tidak terlihat** |
| Anti-pattern `MISTAKE-008` | Dilanggar (pengguna tanpa anggaran) | **Dipatuhi** (payer = operator gudang) |

`IDEA-040` (hotspot silo) juga berbeda: objek silo curah dengan sensor suhu berlapis, bukan kantong hermetik dengan sinyal CO2.

### 10.4 Judul

> **Rancang Bangun Perangkat Pemantau CO2 Berbiaya Rendah untuk Deteksi Dini Kebocoran Kantong Penyimpanan Hermetik Gabah** — **18 kata**

### 10.5 Abstrak

> Penyimpanan hermetik, yaitu penyimpanan gabah dalam kantong plastik multilapis kedap, menekan kerusakan dengan menghambat masuknya oksigen sehingga kadar CO2 di dalam kantong naik akibat respirasi serangga dan biji. Dalam praktiknya kebocoran kecil pada kantong atau segel tidak terlihat dari luar, dan penurunan kadar CO2 merupakan tanda paling awal kegagalan penyimpanan. Tinjauan sistem pemantauan gabah dalam atmosfer termodifikasi menyatakan bahwa pemantauan praktis untuk kantong hermetik yang diperkaya CO2 masih terbatas, terutama karena perangkat yang tersedia tidak dirancang untuk kondisi tersebut. Penelitian ini merancang bangun perangkat pemantau CO2 berbiaya rendah untuk kantong hermetik skala gudang kecil, terdiri atas sensor CO2 nondispersif inframerah, sensor suhu dan kelembapan sebagai koreksi, mikrokontroler dengan pencatatan waktu, serta antarmuka pelaporan sederhana yang memberi peringatan bila laju kenaikan CO2 lebih rendah daripada yang diharapkan. Validasi dilakukan dalam tiga tahap: kalibrasi sensor CO2 terhadap gas standar, uji respons terhadap kantong dengan kebocoran terkontrol pada beberapa ukuran lubang, dan uji lapangan pada kantong hermetik berisi gabah selama periode penyimpanan untuk membandingkan pola CO2 antara kantong utuh dan kantong bocor. Penelitian dibatasi pada deteksi kebocoran melalui sinyal CO2 dan tidak menilai efektivitas pengendalian hama. Luaran yang ditargetkan adalah prototipe terkalibrasi, prosedur uji kebocoran terkontrol, dan laporan karakterisasi ambang deteksi.

### 10.6 Kesulitan teknis

| Kesulitan | Mengapa sulit | Penanganan |
|---|---|---|
| Sensor CO2 NDIR | Sensor murah punya drift dan bergantung suhu/tekanan | Kompensasi suhu dan tekanan; kalibrasi gas standar; sebutkan ketidakpastiannya |
| Kadar CO2 naik lambat | Bisa butuh hari hingga minggu; bukan pengukuran instan | Logging jangka panjang, bukan pengukuran sesaat |
| Kebocoran terkontrol | Harus bisa dibuat berulang dengan ukuran yang diketahui | Lubang jarum terkalibrasi atau katup mikro; dokumentasikan tiap ukuran |
| Variasi biologis | Laju respirasi bergantung kadar air, suhu, dan populasi serangga | Ukur dan laporkan suhu serta kadar air sebagai kovariat |
| Kondisi lapangan | Gudang panas, berdebu, kantong bertumpuk | Enclosure, penyegelan sensor, penempatan probe |
| Klaim | Mudah tergoda mengklaim "mendeteksi kerusakan gabah" | Batasi pada **deteksi kebocoran**, bukan prediksi kerusakan |

### 10.7 RAB

| Komponen | Fungsi | Estimasi |
|---|---|---|
| Sensor CO2 NDIR (mis. MH-Z19/SCD30) | Elemen ukur utama | Rp 350.000 |
| Sensor suhu & RH | Koreksi pembacaan | Rp 60.000 |
| Mikrokontroler + logger SD + RTC | Akuisisi & log | Rp 140.000 |
| Tampilan LCD/OLED | Monitoring lokal | Rp 80.000 |
| Baterai + regulator | Daya portabel | Rp 120.000 |
| Probe/port sampling + selang + filter | Pengambilan gas dari kantong | Rp 150.000 |
| Pompa sampling mikro | Sirkulasi gas | Rp 120.000 |
| Enclosure + penyegel | Ketahanan lapangan | Rp 150.000 |
| Bahan uji kebocoran (jarum, katup mikro, fitting) | **Ground truth** | Rp 100.000 |
| PCB, kabel, konektor, misc | Perakitan | Rp 90.000 |
| **TOTAL** | | **± Rp 1.360.000** |

### 10.8 Batasan yang harus diakui

- **Tidak ada sensor CO2 bersertifikat sebagai referensi.** Kalibrasi bergantung pada gas standar atau alat pinjaman; harus dinyatakan.
- **Waktu pengamatan panjang.** Uji lapangan bisa memakan minggu; ini risiko jadwal TA.
- **Tidak menjawab "apakah gabah rusak"**, hanya "apakah kantong bocor".
- **Kebutuhan lapangan belum saya wawancarai.** Celah dinyatakan oleh tinjauan, bukan oleh pengelola gudang. Wawancara tetap wajib.

### 10.9 Esensi

> Membuat alarm kebocoran yang tidak bisa dilihat mata, untuk penyimpanan yang kegagalannya baru ketahuan saat gabah sudah rusak.

**Kekuatan:** celah dinyatakan sumbernya sendiri; pengguna punya anggaran dan kewenangan (berbeda dari `MISTAKE-008`); biaya rendah; pola instrumen sesuai `pkmKC.txt`.

**Kelemahan:** waktu pengamatan panjang, tidak ada referensi bersertifikat, dan kontribusinya lebih sempit daripada "sistem monitoring gabah" yang sudah banyak.