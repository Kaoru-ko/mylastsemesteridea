# Kandidat Judul TA Terinspirasi `pkmKC.txt` — Plafon Biaya Rp 3.000.000

**Tanggal:** 2026-12-03
**Registry:** `IDEA-068` … `IDEA-072` (status `DRAFT`, belum melalui 4 Tes Kegagalan)
**Acuan pendanaan:** `pkmKC.txt` — 145 judul PKM-KC yang lolos pendanaan (referensi mutlak menurut pengguna)

---

## 0. Catatan Kejujuran Sebelum Membaca

1. **`WebSearch` di sesi ini mengembalikan hasil kosong.** Karena itu **tidak ada satu pun harga komponen di dokumen ini yang terverifikasi.** Semua angka RAB adalah **estimasi kelas komponen**, bukan hasil pengecekan toko. Wajib dicek ulang di marketplace/toko lokal sebelum dipakai di proposal.
2. **`pkmKC.txt` hanya berisi judul**, tanpa metode, luaran, atau bukti teknis. Judul yang lolos dana di sana **bukan bukti** bahwa turunannya akan lolos. Yang bisa diambil dari file itu hanya **pola**.
3. **Standar teknis** (ASTM/ISO/IEEE/AWGS/ATS-ERS) yang dirujuk di bawah **belum diverifikasi teksnya** di sesi ini. Semua ditandai `[verifikasi]`. Tidak ada nomor standar yang dikarang; yang ditulis adalah standar yang memang dikenal ada.
4. **Tidak ada angka prevalensi, akurasi, atau efisiensi yang dikarang.** Di mana angka dibutuhkan tetapi belum bersumber, saya tulis "belum terverifikasi".
5. Semua ide di sini berstatus **`DRAFT`** — belum dievaluasi, belum boleh diklaim layak.

---

## 1. Ringkasan Lima Kandidat

| ID | Esensi | Biaya estimasi | Vonis | Validator utama | Warisan pola dari `pkmKC.txt` |
|---|---|---|---|---|---|
| `IDEA-068` | Dinamometer genggam untuk skrining sarkopenia | ± Rp 1,26 jt | **Sangat bisa** | Beban mati (traceable) + test-retest | baris 12 SPORTIFY; baris 13 |
| `IDEA-069` | Spirometer portabel FEV1/FVC | ± Rp 1,51 jt | **Bisa, dengan syarat** | Kalibrasi volumetrik gravimetri | baris 100 NEUMASCOPE; baris 60 |
| `IDEA-070` | Alat uji tarik mini untuk spesimen cetak 3D | ± Rp 2,24 jt | **Bisa, dengan syarat** | Beban mati + UTM pembanding | baris 13 (paling langsung) |
| `IDEA-071` | Klorofilmeter optik dua panjang gelombang | ± Rp 1,51 jt | **Bisa, risiko sedang** | Spektrofotometer lab | baris 66 CERCO-SMART; baris 123 |
| `IDEA-072` | Rig uji efisiensi termal kompor biomassa (WBT) | ± Rp 1,61 jt | **Bisa, paling mandiri** | Neraca massa bahan bakar + neraca air | baris 79 gasifier sekam; baris 111 ADEM |

Biaya = komponen inti saja. **Belum termasuk** kotak/enclosure, PCB custom, ongkos kirim, dan biaya tak terduga (sisakan 15–20%).

---

## 2. `IDEA-068` — Dinamometer Genggam untuk Skrining Sarkopenia

### 2.1 Judul kerja (3 varian)

1. **Rancang Bangun Dinamometer Genggam Digital Terkalibrasi Beban Mati untuk Skrining Massal Sarkopenia pada Lansia di Posyandu**
2. **GRIPSCALE: Alat Ukur Kekuatan Cengkeram Genggam Berbasis Load Cell dengan Validasi Beban Mati dan Norma Ambang Berbasis Populasi Indonesia**
3. **Rancang Bangun Alat Skrining Sarkopenia Portabel Berbasis Pengukuran Kekuatan Genggam dan Anthropometri untuk Kader Posyandu**

### 2.2 Latar belakang — mengapa mendesak

Sarkopenia (kehilangan massa dan kekuatan otot pada usia lanjut) dipakai sebagai salah satu kriteria penegakan diagnosis oleh kelompok kerja Asia (AWGS 2019) dengan **kekuatan cengkeram genggam sebagai parameter utama**, karena pengukurannya murah dan bisa dilakukan tanpa pencitraan. Ambang yang dipakai AWGS 2019 untuk kekuatan genggam pria dan wanita **wajib dikutip dari dokumen aslinya** `[verifikasi]` — saya tidak menuliskan angkanya karena belum membacanya di sesi ini.

Masalah operasionalnya bukan pada konsep, melainkan pada **alat ukurnya**:

1. **Dinamometer genggam digital yang dipakai dalam penelitian klinis berharga jutaan rupiah** dan jumlahnya terbatas di puskesmas. Akibatnya skrining rutin di posyandu umumnya tidak dilakukan.
2. **Alternatif "murah" (hand grip spring/dial) tidak punya bukti kalibrasi** dan resolusinya kasar, sehingga tidak dapat dipakai untuk membandingkan hasil antar-pemeriksaan atau antar-kader.
3. **Tidak ada jejak pengukuran.** Hasil dicatat di kertas, sehingga tren penurunan kekuatan pada individu yang sama tidak terlihat.

Yang membuat ini **layak jadi TA (bukan hanya PKM)**: alat ini punya *ground truth* yang keras. Load cell dapat dikalibrasi dengan beban mati bersertifikat (anak timbangan kelas M1/M2), dan hasilnya dapat diuji ulang (test-retest) serta dibandingkan terhadap alat referensi. Artinya klaim "akurat" bisa **dibuktikan atau digugurkan**, bukan sekadar dideskripsikan.

### 2.3 Kesulitan teknis yang nyata (jangan dianggap sepele)

| Kesulitan | Mengapa sulit | Cara menanganinya |
|---|---|---|
| **Desain pegangan (handle)** | Kekuatan genggam bergantung pada jarak pegangan (handle span). Jika jarak pegangan berbeda dari alat referensi, angka tidak bisa dibandingkan sama sekali | Handle span harus **dapat disetel** dan dilaporkan; ikuti jarak yang dipakai pada protokol referensi `[verifikasi]` |
| **Kelurusan beban** | Kalau gaya tidak tegak lurus terhadap sumbu load cell, timbul komponen momen dan pembacaan bias | Mekanik satu sumbu + panduan posisi lengan; uji dengan beban mati pada beberapa sudut untuk mengukur galat |
| **Drift dan creep load cell** | Load cell murah mengalami drift suhu dan creep saat dibebani lama | Zero-tracking saat idle; pembacaan diambil pada puncak singkat (<5 s), bukan beban kontinu |
| **Penskalaan HX711** | HX711 punya noise dan gain terbatas; tanpa filter, angka bergetar | Rata-rata bergerak + laju sampel tetap; kalibrasi dua titik (nol dan beban referensi) |
| **Definisi "kekuatan genggam"** | Puncak maksimum vs rata-rata 3 detik memberi angka berbeda | Tetapkan operasionalisasi di metode (mis. puncak maksimum dari 3 percobaan) dan **jangan mengubahnya** di tengah penelitian |
| **Etika subjek manusia** | Penelitian melibatkan lansia | Wajib izin komite etik + informed consent; ini bukan formalitas |

### 2.4 Abstrak (siap pakai, 1 paragraf, ~230 kata)

> Sarkopenia merupakan kondisi penurunan massa dan kekuatan otot yang meningkatkan risiko jatuh, hilangnya kemandirian, dan beban biaya perawatan pada lansia, serta telah diadopsi sebagai kriteria diagnosis oleh kelompok kerja Asia (AWGS 2019) dengan kekuatan cengkeram genggam sebagai salah satu parameter utamanya. Namun skrining rutin di layanan primer terkendala oleh harga dinamometer genggam digital yang tinggi dan keterbatasan jumlah alat, sehingga pengukuran umumnya tidak dilakukan atau dilakukan dengan alat mekanis tanpa bukti kalibrasi. Penelitian ini merancang bangun dinamometer genggam digital berbiaya rendah berbasis load cell dan modul penguat HX711 dengan mikrokontroler, dilengkapi penyimpanan hasil dan antarmuka pelaporan sederhana untuk kader. Rancangan mencakup pegangan yang dapat disetel untuk mengendalikan pengaruh jarak pegangan terhadap pembacaan. Validasi dilakukan dalam dua tahap: (1) kalibrasi statis menggunakan beban mati bersertifikat pada beberapa titik ukur untuk menetapkan linearitas, histeresis, dan galat; (2) uji reliabilitas test-retest pada subjek lansia untuk menetapkan koefisien reliabilitas. Kinerja alat dibandingkan terhadap dinamometer referensi yang tersedia di fasilitas kesehatan mitra. Luaran yang ditargetkan adalah prototipe terkalibrasi beserta prosedur kalibrasi yang dapat direplikasi dan laporan karakterisasi galat, bukan klaim diagnostik. Penelitian dibatasi pada pengukuran kekuatan genggam dan tidak menegakkan diagnosis sarkopenia.

### 2.5 RAB (estimasi, wajib dicek ulang)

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

### 2.6 Referensi (semua perlu diverifikasi)

- AWGS 2019 — *Asian Working Group for Sarcopenia consensus update* (ambang kekuatan genggam) `[verifikasi]`
- EWGSOP2 — konsensus Eropa sarkopenia `[verifikasi]`
- American Society of Hand Therapists — posisi standar pengukuran kekuatan genggam `[verifikasi]`
- Prinsip kalibrasi beban mati / ketertelusuran metrologi (beban kelas M1/M2) `[verifikasi]`
- Datasheet HX711 dan load cell pabrikan (untuk noise, drift, dan spesifikasi mekanik)
- Pedoman pelayanan posyandu / skrining lansia (untuk konteks lokasi) `[verifikasi]`

### 2.7 Esensi

**Satu kalimat:** membuat alat ukur yang sudah terbukti penting tetapi terlalu mahal untuk dipakai rutin, lalu membuktikan bahwa versi murahnya tetap dapat dipercaya.

**Kekuatan:** ground truth keras, biaya paling rendah dari kelima kandidat, mudah diulang, dan hasilnya bisa dipresentasikan sebagai grafik kalibrasi — sangat visual di depan penguji.

**Kelemahan:** novelty rendah (banyak yang pernah membuat). Nilai TA terletak pada **karakterisasi galat dan validasi**, bukan pada alatnya. Kalau Anda hanya membuat alat tanpa kalibrasi dan tanpa studi reliabilitas, ini akan dinilai sebagai tugas praktikum, bukan skripsi.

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