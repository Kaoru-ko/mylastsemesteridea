### MEMORY.md — Registry Utama Status Ide & Buku Besar Bukti
Dokumen ini adalah *Single Source of Truth* untuk **seluruh IDEA-ID dan status terkininya** (baik yang masih `DRAFT`, tertahan karena butuh bukti, aktif tervalidasi, maupun yang gagal dan diarsipkan). Setiap pembaruan wajib disinkronkan ke `IDEATION_REPORT.*` dan di-commit ke branch `IdeJudulTA` (https://github.com/Kaoru-ko/mylastsemesteridea/tree/IdeJudulTA).

---

#### 1. Indeks Status Cepat (Quick Registry)
| IDEA-ID | Tema & Judul Singkat | Status | Iterasi | Sync_State | Ref Terkait |
| ------ | ------ | ------ | ------ | ------ | ------ |
| IDEA-001 | [Pendidikan] Pemantauan Kualitas Udara & Termal Ruang Kelas | FAILED_ARCHIVED | 0/3 | SYNCED | MISTAKE-001 |
| IDEA-002 | [Pendidikan] Alat Bantu Diagnosis Kesalahan Rangkaian Praktikum | FAILED_ARCHIVED | 0/3 | SYNCED | MISTAKE-002 |
| IDEA-003 | [Kesehatan] Pemantauan Suhu & Kelembapan Lemari Obat/Vaksin | SUPERSEDED | 0/3 | SYNCED | N/A |
| IDEA-004 | [Kesehatan] Pemantauan Sisa Volume & Kecepatan Tetesan Infus | DRAFT | 0/3 | SYNCED | N/A |
| IDEA-005 | [Industri] Deteksi Dini Anomali Getaran & Suhu Motor Pompa | DRAFT | 0/3 | SYNCED | N/A |
| IDEA-006 | [Pendidikan] Alat Peraga Pembelajaran Topologi dan Keamanan Jaringan Berbasis ESP32 Wi-Fi 2.4 GHz serta Aplikasi Pendamping untuk Siswa SMK TKJ dan RPL | BLOCKED_PENDING_EVIDENCE | 0/3 | SYNCED | N/A |
| IDEA-013 | [Arsip Gagal] Entri Arsip Kegagalan Sebelumnya | FAILED_ARCHIVED | 0/3 | SYNCED | MISTAKE-005 |
| IDEA-014 | [Energi / PV] Estimasi Indeks Kehilangan Daya Akibat Debu PV (Soiling Ratio) | BLOCKED_PENDING_EVIDENCE | 0/3 | SYNCED | IEC 61724-1:2021 Annex C |
| IDEA-015 | [Sensor / Kimia Air] Sensor Konduktivitas Empat-Elektroda Kompensasi Suhu | VALIDATED_ACTIVE | 0/3 | SYNCED | ISO 7888, ASTM D1125 |
| IDEA-016 | [Kesehatan / Biomekanika] Pemantau Fleksi Lutut & Beban Tumpuan Pasca-ACL | BLOCKED_PENDING_EVIDENCE | 0/3 | SYNCED | - |
| IDEA-017 | [Bangunan / Pencahayaan] Kendali Pencahayaan Hibrida Daylight-LED & Silau Tirai | VALIDATED_ACTIVE | 0/3 | SYNCED | SNI 6197:2020, SNI 7062:2019, IEEE Std 1789-2015 |
| IDEA-018 | [Proteksi Listrik] Deteksi Dini Busur Api Seri 220 VAC HFCT & Zero-Crossing | VALIDATED_ACTIVE | 0/3 | SYNCED | IEC 62606, UL 1699 |
| IDEA-019 | [Manufaktur Aditif / 3D] Pengkondisi & Pengering Filamen Delta-AH, Gravimetri, Tg | REVISING | 1/3 | SYNCED | ASTM D6980 (kadar air), ASTM D3418/E1356 (Tg), ASTM D638 |
| IDEA-020 | [Arsip Gagal] Entri Arsip Kegagalan Sebelumnya | FAILED_ARCHIVED | 0/3 | SYNCED | MISTAKE-006 |
| IDEA-021 | [HVAC / FDD] Diagnosis Undercharge Refrigeran & Fouling Kondensor | REVISING | 2/3 | SYNCED | ASHRAE Guideline 22, ISO 5149 |
| IDEA-022 | [NDT / Metrologi] Alat Ukur Ketebalan Lapisan Non-Konduktif Dual-Mode | BLOCKED_PENDING_EVIDENCE | 0/3 | SYNCED | - |
| IDEA-023 | [Pertambangan / Geoteknik] Peringatan Dini Pergeseran Dinding Terowongan | BLOCKED_PENDING_EVIDENCE | 0/3 | SYNCED | Kepmen ESDM No. 1827K/30/MEM/2018 |
| IDEA-024 | [Kualitas Air / Optik] Turbidimeter Rasio Nefelometrik IR 860 nm | VALIDATED_ACTIVE | 0/3 | SYNCED | ISO 7027-1:2016, SNI 06-6989.25-2005 |
| IDEA-025 | [Kontrol / Mekatronika] Kendali Posisi & Kompensasi Backlash Lead-Screw | BLOCKED_PENDING_EVIDENCE | 0/3 | SYNCED | - |
| IDEA-026 | [Baterai / Second-Life] Karakterisasi SoH & DCIR HPPC 4-Kawat Kelvin Li-Ion | VALIDATED_ACTIVE | 0/3 | SYNCED | IEC 61960-3:2017, USABC HPPC |
| IDEA-027 | [Kualitas Daya Listrik] Pemantauan Kualitas Daya & Ketidakseimbangan Fasa ESP32 | REVISING | 1/3 | SYNCED | IEC 61000-4-30, NEMA MG 1, IEEE 1159 |
| IDEA-028 | [Arsip Gagal] Entri Arsip Kegagalan Sebelumnya | FAILED_ARCHIVED | 0/3 | SYNCED | MISTAKE-007 |
| IDEA-029 | [Pembangkit Pikohidro / ELC] ELC Biner Zero-Crossing SEIG Pikohidro | BLOCKED_PENDING_EVIDENCE | 0/3 | SYNCED | - |
| IDEA-030 | [Kesehatan / Rantai Dingin Darah] Pemantauan Suhu & Getaran Transportasi Darah | BLOCKED_PENDING_EVIDENCE | 0/3 | SYNCED | Permenkes No. 91 Tahun 2015 |
| IDEA-031 | [Kesehatan Kerja / Getaran] Pemantauan Dosis Getaran Lengan-Tangan MEMS Wh | BLOCKED_PENDING_EVIDENCE | 0/3 | SYNCED | ISO 5349, ISO 8041, Permenaker No. 5/2018 |
| IDEA-032 | [Energi Terbarukan / Biogas] Pemantauan Laju Biogas STP & Komposisi NDIR | BLOCKED_PENDING_EVIDENCE | 0/3 | SYNCED | VDI 4630 |
| IDEA-033 | [Termofisika / Isolasi Termal] Alat Ukur Konduktivitas Termal Guarded Hot Plate | BLOCKED_PENDING_EVIDENCE | 0/3 | SYNCED | ASTM C177, ISO 8302, NIST |
| IDEA-034 | [Kesehatan / Cold Chain Vaksin] Pemantauan Rantai Dingin Vaksin Rutin 2-8 C | BLOCKED_PENDING_EVIDENCE | 0/3 | SYNCED | Revived/Locked from IDEA-003; Permenkes No. 12/2017, WHO PQS E006 |
| IDEA-035 | [Agrikultur / Jamur] Pengendalian Suhu, Kelembapan & Sirkulasi Ruang Jamur Tiram | BLOCKED_PENDING_EVIDENCE | 0/3 | SYNCED | Literatur budidaya; ISO 7726 (verifikasi) |
| IDEA-036 | [Kesehatan / Sterilisasi] Verifikasi Siklus Autoklaf F0 | BLOCKED_PENDING_EVIDENCE | 0/3 | SYNCED | ISO 17665-1, ISO 11140-1 (verifikasi) |
| IDEA-037 | [Keselamatan Lab] Pemantauan Kinerja Fume Hood | EVALUATING | 0/3 | SYNCED | ASHRAE 110, EN 14175 (verifikasi) |
| IDEA-038 | [K3 / Tekanan Panas] WBGT Pekerja Outdoor | BLOCKED_PENDING_EVIDENCE | 0/3 | SYNCED | ISO 7243, ISO 7726 (verifikasi) |
| IDEA-039 | [K3 / Kebisingan] Dosis Kebisingan Kerja | EVALUATING | 0/3 | SYNCED | IEC 61672-1, ISO 9612, Permenaker 5/2018 (verifikasi) |
| IDEA-040 | [Pascapanen / Silo] Hotspot Silo Gabah | BLOCKED_PENDING_EVIDENCE | 0/3 | SYNCED | SNI 0224:2022, SNI 6128:2020 (verifikasi) |
| IDEA-041 | [Energi / PV] Pelacak Kurva I-V Panel Surya | EVALUATING | 0/3 | SYNCED | IEC 60904, IEC 61724-1 (verifikasi) |
| IDEA-042 | [Akuakultur / DO] Oksigen Terlarut Kolam | BLOCKED_PENDING_EVIDENCE | 0/3 | SYNCED | ISO 5814 (verifikasi) |
| IDEA-043 | [Agrikultur / Hidroponik] Dosing Nutrisi EC/pH | EVALUATING | 0/3 | SYNCED | ISO 7888 (EC) (verifikasi) |
| IDEA-044 | [Bangunan / IAQ] Kualitas Udara & Ventilasi | EVALUATING | 0/3 | SYNCED | ASHRAE 62.1 (verifikasi) |
| IDEA-045 | [Agrikultur / Irigasi] Irigasi Presisi | EVALUATING | 0/3 | SYNCED | FAO 56, ISO 11274 (verifikasi) |
| IDEA-046 | [Agrikultur / Hama] Light Trap Pintar | EVALUATING | 0/3 | SYNCED | Pedoman IPM (verifikasi) |
| IDEA-047 | [Energi / DC] Monitoring Surya Mandiri Tegangan Rendah | EVALUATING | 0/3 | SYNCED | IEC 61724-1 (verifikasi) |
| IDEA-048 | [Pascapanen / Gabah] Pengukuran Kadar Air Gabah untuk Petani Kecil | FAILED_ARCHIVED | 0/3 | SYNCED | MISTAKE-008 |
| IDEA-049 | [Peternakan / Kandang] Iklim & Amonia Kandang Broiler + Kendali Ventilasi | BLOCKED_PENDING_EVIDENCE | 0/3 | SYNCED | Pedoman peternakan; THI (verifikasi) |
| IDEA-050 | [Peternakan / Susu] Suhu & Mutu Susu di Koperasi | EVALUATING | 0/3 | SYNCED | SNI susu segar (verifikasi) |
| IDEA-051 | [Agrikultur / Lebah] Sarang Lebah/Kelulut: Berat, Suhu, RH, Suara | BLOCKED_PENDING_EVIDENCE | 0/3 | SYNCED | Pedoman budidaya lebah (verifikasi) |
| IDEA-052 | [Pangan / Pengeringan] Smart Dryer Brem ESP32: Suhu + Penurunan Massa | BLOCKED_PENDING_EVIDENCE | 0/3 | SYNCED | Metode oven (AOAC/SNI, verifikasi); SNI brem (verifikasi) |
| IDEA-053 | [Pertanian / Benih] Smart Seed Germination Chamber: Suhu, RH, Fotoperiod | EVALUATING | 0/3 | SYNCED | Uji germinasi ISTA (verifikasi); SNI benih (verifikasi) |
| IDEA-054 | [Pascapanen / Cold Storage] Monitoring Cold Storage Sayur: Suhu, RH, CO2 | EVALUATING | 0/3 | SYNCED | Pedoman penyimpanan sayur (verifikasi); logger terkalibrasi |
| IDEA-055 | [Akuakultur / Pakan] Smart Fish Feed Dispenser: Jadwal + Konsumsi | EVALUATING | 0/3 | SYNCED | FCR (metrik baku); pedoman budidaya (verifikasi) |
| IDEA-056 | [Peternakan / Hatchery] Egg Candling & Fertility Counting | EVALUATING | 0/3 | SYNCED | Candling manual (ground truth); pedoman hatchery (verifikasi) |
| IDEA-057 | [Akuakultur / Aquaponics] Smart Aquaponics: DO, pH, EC, Suhu | EVALUATING | 0/3 | SYNCED | Winkler/ISO 5814 (verifikasi); pedoman akuaponik (verifikasi) |
| IDEA-058 | [Konstruksi / Beton] Maturity Meter Beton: Suhu Tertanam & Nurse-Saul | EVALUATING | 0/3 | SYNCED | ASTM C1074 (verifikasi); SNI 2847 (verifikasi) |
| IDEA-059 | [Pangan / Pengeringan] Alat Ukur Aktivitas Air (aw) Portabel | EVALUATING | 0/3 | SYNCED | ASTM E104 (verifikasi); ISO 21807 (verifikasi) |
| IDEA-060 | [Sanitasi / Air] Inkubator 35 C Peltier + Skoring MPN Coliform | EVALUATING | 0/3 | SYNCED | Metode MPN baku (verifikasi); Permenkes air minum (verifikasi) |
| IDEA-061 | [Air Minum / UV] Reaktor Desinfeksi UV-C Dosis Terverifikasi | EVALUATING | 0/3 | SYNCED | Panduan desinfeksi UV (verifikasi); NSF/ANSI 55 (verifikasi) |
| IDEA-062 | [Kemasan Pangan] Uji Kebocoran Kemasan Vacuum Decay | EVALUATING | 0/3 | SYNCED | ASTM F2338, ASTM D3078 (verifikasi) |
| IDEA-063 | [Jaringan / Kabel] Lokalisasi Gangguan & Panjang Kabel LAN via TDR | EVALUATING | 0/3 | SYNCED | Prinsip TDR (d=v*t/2); TIA-568/ISO 11801 (verifikasi) |
| IDEA-064 | [Jaringan / PoE] Analisis Daya PoE & Sisa Panjang Kabel Maksimum | EVALUATING | 0/3 | SYNCED | IEEE 802.3af/at/bt; TIA-568 (verifikasi) |
| IDEA-065 | [Jaringan / FTTH] Verifikator Anggaran Redaman GPON G.984 | EVALUATING | 0/3 | SYNCED | ITU-T G.984; loss splitter 10log10(N); IEC 61300-3-4 (verifikasi) |
| IDEA-066 | [Jaringan / Kinerja] Uji Ethernet Portabel RFC 2544 | EVALUATING | 0/3 | SYNCED | RFC 2544, IEEE 1588 PTP (verifikasi) |
| IDEA-067 | [Jaringan / Nirkabel] Lokalisasi Sumber Gangguan Wi-Fi Multi-Titik | EVALUATING | 0/3 | SYNCED | Rencana kanal 1/6/11; FSPL (hitungan sendiri); IEEE 802.11 (verifikasi) |
| IDEA-068 | [Kesehatan / Geriatri] Dinamometer Genggam Lebar Pegangan Disetel + Karakterisasi Galat | FAILED_ARCHIVED | 0/3 | SYNCED | MISTAKE-009 |
| IDEA-073 | [Kesehatan / Geriatri] Stasiun Skrining Tiga Komponen Fungsional AWGS Portabel | FAILED_ARCHIVED | 0/3 | SYNCED | MISTAKE-014 |
| IDEA-069 | [Kesehatan / Paru] Spirometer Portabel FEV1/FVC Validasi Volumetrik | FAILED_ARCHIVED | 0/3 | SYNCED | MISTAKE-010 |
| IDEA-070 | [Manufaktur / Uji Material] Alat Uji Tarik Mini Spesimen Cetak 3D | FAILED_ARCHIVED | 0/3 | SYNCED | MISTAKE-011 |
| IDEA-071 | [Agrikultur / Optik] Klorofilmeter Dua Panjang Gelombang | FAILED_ARCHIVED | 0/3 | SYNCED | MISTAKE-012 |
| IDEA-072 | [Energi / Termal] Rig Uji Efisiensi Kompor Biomassa (WBT) | FAILED_ARCHIVED | 0/3 | SYNCED | MISTAKE-013 |
| IDEA-075 | [Pascapanen / Hermetik] Pemantau CO2 Deteksi Kebocoran Kantong Hermetik Gabah | DRAFT | 0/3 | SYNCED | Celah dinyatakan tinjauan (DOI 10.1016/j.heliyon.2025.e42347) |

---

#### 2. Ledger Detail Per Ide
##### IDEA-001
* **Judul:** Rancang Bangun Sistem Pemantauan Kualitas Udara dan Ketidaknyamanan Termal Ruang Kelas Berbasis Sensor Lingkungan dan Notifikasi Otomatis
* **Status:** FAILED_ARCHIVED
* **Sync_State:** SYNCED
* **Iterasi Revisi:** 0/3
* **Konteks Masalah & Kontribusi:** Pemantauan suhu dan kadar CO2/partikel di ruang kelas/praktikum untuk mencegah mahasiswa cepat mengantuk, pusing, dan turun konsentrasi saat kuliah berlangsung.
* **Evidence_Log:**
  * [Iterasi 0 - DRAFT]: Rumusan awal menyasar ruang kelas/praktikum dengan pengujian perbandingan sensor terhadap alat terkalibrasi.
  * [Iterasi 0 - EVALUATING -> FAILED_ARCHIVED]: Gugur pada Tes 1 (`PROBLEM_FAILURE`). Hasil kritisi menunjukkan ruangan kampus sudah ber-AC dan berventilasi, serta rasa kantuk mahasiswa dipengaruhi variabel lain (penerangan, bangku, suara dosen, kurang istirahat, kondisi medis) tanpa bukti kuat bahwa udara adalah penyebab utama.
* **Unblock_Trigger / Re-eval_Ref:** Lihat `MISTAKE-001`
* **Mistake_Ref:** MISTAKE-001

---

##### IDEA-002
* **Judul:** Sistem Alat Bantu Diagnosis Kesalahan Rangkaian Dasar Praktikum Mikrokontroler Berbasis Pengukuran Tegangan dan Kontinuitas
* **Status:** FAILED_ARCHIVED
* **Sync_State:** SYNCED
* **Iterasi Revisi:** 0/3
* **Konteks Masalah & Kontribusi:** Membantu mahasiswa melacak *short circuit*, salah polaritas/pin, dan *loose connection* pada breadboard praktikum mikrokontroler.
* **Evidence_Log:**
  * [Iterasi 0 - DRAFT]: Rumusan awal menyasar efisiensi waktu troubleshooting di meja praktikum mahasiswa.
  * [Iterasi 0 - EVALUATING -> FAILED_ARCHIVED]: Gugur pada Tes 2 (`SOLUTION_FAILURE`). Hasil kritisi menunjukkan perangkat edukasi rangkaian dasar sudah banyak tersedia di pasar daring (model buku tombol, balok magnetik, dan alat uji kontinuitas) dengan harga jauh lebih murah dan kualitas teruji, sementara usulan belum memiliki pembeda signifikan.
* **Unblock_Trigger / Re-eval_Ref:** Lihat `MISTAKE-002`
* **Mistake_Ref:** MISTAKE-002

---

##### IDEA-003
* **Judul:** Sistem Pemantauan Suhu dan Kelembapan Lemari Penyimpanan Sediaan Farmasi Berbasis Peringatan Ambang Batas Real-Time
* **Status:** SUPERSEDED
* **Sync_State:** SYNCED
* **Iterasi Revisi:** 0/3
* **Konteks Masalah & Kontribusi:** Pemantauan kestabilan suhu dan kelembapan pada lemari penyimpanan obat, reagen, atau vaksin di fasilitas kesehatan (klinik/puskesmas/apotek) untuk mencegah penurunan mutu sediaan.
* **Evidence_Log:**
  * [Iterasi 0 - DRAFT]: Rumusan awal menyasar fluktuasi suhu lemari farmasi dengan skenario pintu terbuka dan beban pendinginan.
  * [Iterasi 0 - EVALUATING -> BLOCKED_PENDING_EVIDENCE]: Hasil kritisi menekankan bahwa setiap jenis obat dan vaksin memiliki rentang suhu penyimpanan yang berbeda. Ide belum terbukti gagal secara teknis, tetapi tertahan karena belum menetapkan jenis sediaan target, referensi standar medisnya, dan bukti urgensi di lokasi spesifik.
* **Unblock_Trigger / Re-eval_Ref:** Superseded-By: IDEA-034; ruang lingkup dikunci ke rantai dingin vaksin rutin 2-8 C.
* **Evidence_Log:**
  * [Iterasi 0 - SUPERSEDED]: Ruang lingkup dikunci ke IDEA-034 (rantai dingin vaksin rutin 2-8 C).
* **Mistake_Ref:** N/A

---

##### IDEA-004
* **Judul:** Rancang Bangun Sistem Pemantauan Sisa Volume dan Kecepatan Tetesan Infus Berbasis Sensor Optik dan Load Cell
* **Status:** DRAFT
* **Sync_State:** SYNCED
* **Iterasi Revisi:** 0/3
* **Konteks Masalah & Kontribusi:** Pemantauan sisa volume cairan dan laju tetesan infus untuk mengurangi keterlambatan deteksi saat cairan hampir habis atau aliran terhenti pada skenario simulasi ruang perawatan.
* **Evidence_Log:**
  * [Iterasi 0 - DRAFT]: Ide baru dicatat. Belum menjalani sesi kritisi dan audit 4 Tes Kegagalan.
* **Unblock_Trigger / Re-eval_Ref:** Menunggu sesi kritisi awal (fokus evaluasi: komparasi dengan *infusion pump* eksisting, stabilitas pembacaan *load cell* terhadap gerakan tiang infus, dan batasan keamanan alat medis).
* **Mistake_Ref:** N/A

---

##### IDEA-005
* **Judul:** Sistem Deteksi Dini Anomali Getaran dan Suhu Motor Pompa Industri Berbasis Sensor Akselerometer dan Temperatur
* **Status:** DRAFT
* **Sync_State:** SYNCED
* **Iterasi Revisi:** 0/3
* **Konteks Masalah & Kontribusi:** Pemantauan dini keausan *bearing*, *misalignment*, dan *overheating* pada motor induksi atau pompa utilitas/industri untuk mencegah *unplanned downtime*.
* **Evidence_Log:**
  * [Iterasi 0 - DRAFT]: Ide baru dicatat. Belum menjalani sesi kritisi dan audit 4 Tes Kegagalan.
* **Unblock_Trigger / Re-eval_Ref:** Menunggu sesi kritisi awal (fokus evaluasi: ketersediaan unit motor/pompa nyata untuk pengujian, metode simulasi *fault* tanpa merusak aset industri, dan penetapan ambang batas getaran standar ISO 10816/20816).
* **Mistake_Ref:** N/A

---

##### IDEA-006
* **Judul:** Alat Peraga Pembelajaran Topologi dan Keamanan Jaringan Berbasis ESP32 Wi-Fi 2.4 GHz serta Aplikasi Pendamping untuk Siswa SMK TKJ dan RPL
* **Status:** BLOCKED_PENDING_EVIDENCE
* **Sync_State:** SYNCED
* **Iterasi Revisi:** 0/3
* **Konteks Masalah & Kontribusi:** Alat peraga pembelajaran topologi dan keamanan jaringan berbasis node ESP32 Wi-Fi 2.4 GHz dan aplikasi pendamping untuk siswa SMK jurusan TKJ dan RPL.
* **Evidence_Log:**
  * [Iterasi 0 - EVALUATING -> BLOCKED_PENDING_EVIDENCE]: Audit awal 4 Tes menemukan: (1) Belum ada bukti masalah lapangan/kurikulum SMK target; (2) Konsep 'ESP32 seperti router' berisiko miskonsepsi routing & kalah dari simulator gratis (Packet Tracer/GNS3) maupun MikroTik (risiko `SOLUTION_FAILURE` seperti `MISTAKE-002`); (3) Risiko interferensi kanal Wi-Fi 2.4 GHz & batas SoftAP saat dipakai massal di kelas (`FEASIBILITY_FAILURE`); (4) Aspek keamanan jaringan masih bayangan mentah tanpa standar kurikulum (dicegah dari `HALLUCINATED_SOLUTION`).
  * [Iterasi 0 - UPDATE BUKTI LAPANGAN -> TETAP BLOCKED_PENDING_EVIDENCE]: Bukti lapangan baru dicatat: (a) Testimoni alumni SMKN 5 Kota Madiun (TKJ) bahwa praktik topologi & keamanan jaringan hanya menggunakan simulasi komputer & MikroTik tanpa alat peraga fisik; (b) Observasi langsung di SMK Swasta PGRI 1 Candiboko menemukan 0 alat peraga, hanya 1 lab kecil berisi 16 PC (Core i5 Gen 3, RAM 6 GB) yang tidak memadai untuk simulator virtualisasi berat (GNS3/EVE-NG), namun sekolah tersebut berjurusan RPL. Celah tersisa: (1) Risiko salah sasaran kurikulum jika objek uji hanya berjurusan RPL; (2) Belum ada silabus/CP resmi & wawancara guru; (3) Desain teknis mitigasi interferensi Wi-Fi 2.4 GHz (16+ node), eliminasi miskonsepsi 'ESP32 seperti router', dan spesifikasi modul keamanan jaringan belum ditetapkan.
* **Unblock_Trigger / Re-eval_Ref:** (1) Verifikasi kesesuaian silabus/CP SMK target (pastikan apakah materi topologi & keamanan jaringan fisik masuk CP RPL di SMK PGRI 1 Candiboko, atau tetapkan SMKN 5 Kota Madiun / SMK jurusan TKJ sebagai objek utama); (2) Wawancara terstruktur dengan guru pengampu lab mengenai kendala pemahaman siswa pada simulasi PC/MikroTik; (3) Desain arsitektur non-router yang memitigasi interferensi kanal Wi-Fi 2.4 GHz untuk skala 16-32 siswa; (4) Spesifikasi modul praktikum keamanan jaringan terukur sesuai standar kurikulum SMK.
* **Mistake_Ref:** N/A

---

##### IDEA-075
* **Judul:** Rancang Bangun Perangkat Pemantau CO2 Berbiaya Rendah untuk Deteksi Dini Kebocoran Kantong Penyimpanan Hermetik Gabah
* **Status:** DRAFT
* **Sync_State:** SYNCED
* **Iterasi Revisi:** 0/3
* **Konteks Masalah & Kontribusi:** Kebocoran kecil pada kantong hermetik tidak terlihat dari luar, dan melambatnya kenaikan CO2 merupakan tanda paling awal kegagalan penyimpanan. Tinjauan sistem pemantauan gabah atmosfer termodifikasi menyatakan celah praktis untuk kantong hermetik diperkaya CO2 (DOI `10.1016/j.heliyon.2025.e42347`). Pengguna adalah pengelola gudang/koperasi yang punya anggaran dan kewenangan tindak lanjut — berbeda dari `IDEA-048` yang gugur karena menyasar petani tanpa anggaran (`MISTAKE-008`).
* **Evidence_Log:**
  * [Iterasi 0 - DRAFT]: Dibuat setelah audit yang mengarsipkan `IDEA-068`–`073`. **Celah dinyatakan oleh sumber**, bukan disimpulkan dari pencarian kosong. Estimasi komponen Rp 1,36 juta; setiap item < Rp 1 juta. Validasi: kalibrasi gas standar, kebocoran terkontrol (lubang jarum terkalibrasi), uji lapangan kantong utuh vs bocor. Risiko: waktu pengamatan berminggu-minggu dan tidak ada sensor CO2 referensi bersertifikat. Belum menjalani 4 Tes Kegagalan.
* **Unblock_Trigger / Re-eval_Ref:** Menunggu 4 Tes Kegagalan. Prasyarat: akses gudang/koperasi penyimpanan hermetik; gas standar CO2 atau sensor referensi pinjaman; kantong hermetik + gabah untuk uji lapangan; durasi pengamatan memadai; wawancara pengelola gudang.
* **Mistake_Ref:** N/A

---

#### 3. Catatan Sesi 2026-11-26
* **Total registry:** 51 ide (001-006 dari remote + 013-057 dari pembaruan lokal). ID 007-012 tidak dipakai (gap historis).
* **IDEA-053–057 (kandidat matang):** seed germination chamber, cold storage sayur, fish feed dispenser, egg candling, aquaponics. Status `EVALUATING`; akses lab/kolam/hatchery menjadi Unblock_Trigger.
* **IDEA-052 (KEEP baru):** Smart Dryer Brem berbasis ESP32; pengendalian suhu + monitoring penurunan massa untuk konsistensi kadar air. Status `BLOCKED_PENDING_EVIDENCE`; butuh baseline produsen, definisi produk, dan akses oven.
* **Tiga judul KEEP:** jamur tiram = `IDEA-035`; kualitas daya = revisi `IDEA-027`; filamen = revisi `IDEA-019`.
* **Revisi:** `IDEA-019` dan `IDEA-027` -> `REVISING` 1/3 dengan catatan teknis (ASTM D6980 bukan Tg; ADC internal ESP32 tidak memadai).
* **Kandidat baru:** `IDEA-035`-`IDEA-047` dan `IDEA-049`-`IDEA-051`; status `BLOCKED_PENDING_EVIDENCE` atau `EVALUATING` sesuai akses. `IDEA-048` -> `FAILED_ARCHIVED` (`MISTAKE-008`).
* **Legacy:** `IDEA-013/020/028` dan `MISTAKE-005/006/007` ditandai legacy tanpa data; tidak dipakai sebagai bukti aktif; digantikan oleh `IDEA-049/050/051`.
* **Catatan bukti:** standar bertanda `(verifikasi)` belum diverifikasi edisinya; tidak ada DOI baru yang dikarang. Hitungan psikrometri, F0, propagasi error, dan resolusi gravimetri adalah hitungan sendiri dan dapat direproduksi.

---

#### 4. Catatan Sesi 2026-12-03 — Turunan Referensi Mutlak `pkmKC.txt`
* **Sumber acuan:** `pkmKC.txt` (145 judul PKM-KC yang lolos pendanaan) ditetapkan pengguna sebagai referensi mutlak. File ini hanya dipakai sebagai *pola kelayakan* (proporsi tema, kombinasi sensor + inferensi, kejelasan luaran), **bukan** sebagai bukti bahwa judul turunan akan lolos.
* **Pola yang terbaca dari 145 judul:** dominan IoT (27 kemunculan "IoT") + deep learning (15) + kecerdasan buatan (11); tema disabilitas/inklusi (13), kesehatan klinis (puluhan), dan kebencanaan (5) sangat sering; tema pascapanen/peternakan/akuakultur hampir tidak ada (gabah=0, ternak=0). Lima judul turunan sengaja **tidak** meniru klaster jenuh tersebut.
* **Judul turunan (5, semua `EVALUATING` 0/3):** `IDEA-058` maturity meter beton; `IDEA-059` alat ukur aktivitas air; `IDEA-060` inkubator Peltier + skoring MPN coliform; `IDEA-061` reaktor UV-C dosis terverifikasi; `IDEA-062` uji kebocoran kemasan vacuum decay.
* **Gate 2 (dedup):** tidak ada entri setara di `MEMORY.md` maupun `MISTAKES.md`; tidak ada penabrak `Anti-Pattern` aktif. Klaster kesehatan disensor (tunanetra, tuberkulosis, stunting, diabetes, stroke, PPG) karena sudah jenuh di `pkmKC.txt` maupun registry.
* **Risiko yang dinyatakan terbuka:** kelima ide berbagi pola "sensor + pembacaan digital" yang juga umum di `pkmKC.txt`; tanpa kalibrasi terhadap metode baku, keunggulan klaim tidak terbukti. Semua standar yang dirujuk masih bertanda `(verifikasi)`.
* **Belum dilakukan:** evaluasi 4 Tes penuh dan keputusan `PROVISIONAL_PASS`/`FAILED_ARCHIVED`. Status tetap `EVALUATING` sampai `Unblock_Trigger` masing-masing terpenuhi.
* **Sinkronisasi:** `IDEATION_REPORT.csv`, `.txt`, `.xlsx` diregenerasi dari registry (total 56 ide).

---

#### 5. Catatan Sesi 2026-12-03 — Turunan Klaster Jaringan Komputer
* **Temuan penting soal korpus:** `pkmKC.txt` **tidak memuat satu pun judul jaringan komputer**. Hitungan kata kunci: "jaringan" hanya 1 kemunculan dan itulah "JARINGAN SARAF TIRUAN" (bukan jaringan komputer); "wifi"/"wi-fi"/"ethernet"/"kabel"/"router" = 0; "LAN" 20 kemunculan seluruhnya pecahan kata lain ("RIPSI LANJUTA", "PENGAMBILAN KEP", "MELANOMA", "GELANG"). Yang ada hanyalah klaster **komunikasi nirkabel jarak jauh/offline**: LoRa (2), nirinternet (1), blank spot (1), radio tanpa sinyal (2), enkripsi (2).
* **Konsekuensi metodologis (dinyatakan terbuka):** tidak ada preseden jaringan komputer di korpus, sehingga kelima judul baru ini **tidak memiliki bukti pendukung dari `pkmKC.txt`**. Yang ditiru dari korpus hanyalah *bentuk*nya — instrumen dengan keluaran terukur (pola `IDEA-058`-`062` dan judul "ALAT KARAKTERISASI CREEP POLIMER … TERJANGKAU"), bukan pola temanya.
* **Judul turunan (5, semua `EVALUATING` 0/3):** `IDEA-063` TDR kabel LAN; `IDEA-064` analisis daya PoE; `IDEA-065` verifikator anggaran redaman GPON; `IDEA-066` uji kinerja Ethernet RFC 2544; `IDEA-067` lokalisasi sumber gangguan Wi-Fi.
* **Gate 2 (dedup):** tidak ada entri setara di `MEMORY.md`. `IDEA-006` (alat peraga ESP32 untuk SMK) berbeda pada objek dan nilai tambah: edukasi topologi vs instrumentasi pengukuran. Tidak ada penabrak `Anti-Pattern` aktif.
* **Risiko per ide:** `IDEA-063` butuh sampler cepat (batas resolusi); `IDEA-064` butuh sumber PoE + PD nyata; `IDEA-065` berisiko `SOLUTION_FAILURE` karena OPM murah; `IDEA-066` **standar RFC 2544 belum terverifikasi** (halaman 404) sehingga seluruh angka wajib ditahan; `IDEA-067` paling rentan `SOLUTION_FAILURE` karena aplikasi Wi-Fi Analyzer gratis.
* **Yang sudah terbaca dari sumber (bukan karangan):** rumus dan polaritas pantulan TDR serta velocity factor ±0,66; kelas PSE/PD 802.3af/at/bt, resistansi pasangan 20 Ω (Cat3)/12,5 Ω (Cat5), deteksi 19-26,5 kΩ; kelas redaman G.984 A-D (5-35 dB) dan splitter 16-64 pelanggan; spasi kanal 1/6/11 25 MHz vs okupansi DSSS 22 MHz.
* **Hitungan sendiri (dapat direproduksi):** resolusi TDR 10 ns ≈ 1 m; jatuh tegangan 12,5 Ω × 0,6 A = 7,5 V; loss splitter 1:32 = 10log10(32) ≈ 15,05 dB; FSPL 2,437 GHz pada 1 m ≈ 40,2 dB.
* **Sinkronisasi:** laporan diregenerasi dari registry (total 61 ide).

---

#### 6. Catatan Sesi 2026-12-03 — Kandidat Judul TA (Plafon Rp 3.000.000)
* **Permintaan pengguna:** lima judul TA terinspirasi `pkmKC.txt`, biaya komponen ≤ Rp 3 juta, disertai abstrak, latar belakang urgensi, kesulitan teknis, referensi, RAB, dan esensi.
* **Dokumen rinci:** `KANDIDAT_TA_PKMKC.md` (root repo). Registry mencatat ringkasannya sebagai `IDEA-068`–`072`, status `DRAFT`.
* **Warisannya dari `pkmKC.txt` adalah POLA INSTRUMEN, bukan tema.** Baris yang diacu: 12 (SPORTIFY, pose estimation), 13 (alat karakterisasi creep polimer terjangkau — pola paling langsung), 60 & 100 (skrining napas), 66 & 123 (klasifikasi penyakit daun), 79 & 111 (gasifier sekam, pendinginan pasif), 129 (penyimpanan cabai), 143 (pendinginan vakum).
* **Lima kandidat + estimasi biaya komponen:** `IDEA-068` dinamometer genggam sarkopenia (± Rp 1,26 jt); `IDEA-069` spirometer portabel (± Rp 1,51 jt); `IDEA-070` alat uji tarik mini (± Rp 2,24 jt); `IDEA-071` klorofilmeter optik (± Rp 1,41 jt); `IDEA-072` rig WBT kompor biomassa (± Rp 1,61 jt).
* **Vonis:** 068 paling aman; 069 bisa dengan syarat spirometer referensi; 070 nilai tertinggi tetapi risiko mekanik tertinggi; 071 bergantung total pada spektrofotometer; 072 paling mandiri tetapi kebaruan terendah.
* **Catatan kejujuran yang ditulis di dokumen:** (1) `WebSearch` kosong sepanjang sesi, sehingga **semua harga adalah estimasi kelas komponen dan belum terverifikasi**; (2) seluruh standar bertanda `[verifikasi]` belum dibaca teksnya; (3) tidak ada angka prevalensi/akurasi/efisiensi yang dikarang; (4) kelima ide tetap `DRAFT` dan belum menjalani 4 Tes Kegagalan.
* **Gate 2:** tidak ada entri setara pada masalah, objek lapangan, dan nilai tambah di `MEMORY.md`/`MISTAKES.md`; tidak ada penabrak `Anti-Pattern` aktif (`MISTAKE-002` kit edukasi murah; `MISTAKE-008` pengguna tanpa anggaran).
* **Sinkronisasi:** laporan diregenerasi dari registry (total 66 ide).

---

#### 7. Catatan Sesi 2026-12-03 — Pendalaman `IDEA-068` dengan Data Nyata
* **Perubahan arah (bukan kosmetik):** premis "alat mahal" diganti dengan premis yang didukung data, yaitu **Indonesia sedang merevisi ambang batas sarkopenia sementara selisih antar-alat ukur lebih besar daripada selisih antar-ambang.** Pembeda rancangan berpindah dari "murah" ke "lebar pegangan dapat disetel + posisi tercatat + kalibrasi lapang + Bland–Altman".
* **Data yang berhasil diperoleh (abstrak Europe PMC, benar-benar terbaca):**
  * Prevalensi possible sarcopenia Indonesia **51,1%** dari 1.598 lansia ILAS 2023 — Halilintar & Pujiyanto, Belitung Nurs J 2026, DOI `10.33546/bnj.4368`.
  * Ambang khusus Indonesia **21,15 kg (pria) / 14,34 kg (wanita)** — Setiati dkk., Front Med 2025, DOI `10.3389/fmed.2025.1536848`.
  * Ambang AWGS 2019 **<28 kg pria / <18 kg wanita** — Chen dkk., JAMDA 2020, DOI `10.1016/j.jamda.2019.12.012` (nilai dari rekam indeks, **PDF primer belum dibaca**).
  * Selisih antar-alat **9,44 kg**, GripAble = 63,3% Jamar — DOI `10.1177/17589983251322537`.
  * Kesepakatan antar-alat tidak stabil: Camry vs Jamar r=0,82/0,81 — DOI `10.22540/jfsf-11-101`.
  * Tanpa lebar genggam dapat disetel → kesepakatan absolut tidak stabil — DOI `10.1177/17589983251347238`.
  * Lebar pegangan 4–7 cm mengubah gaya genggam — DOI `10.1177/001872089303500311`.
  * Rincian protokol posisi menaikkan nilai tercatat — DOI `10.1080/07853890.2025.2453077`.
  * Reliabilitas test-retest alat digital ICC 0,96 (0,94–0,98) — DOI `10.1016/j.jesf.2026.200476`.
  * Prevalensi pendukung: 45,5% (DOI `10.4235/agmr.24.0144`); 41,4% puskesmas/DM (DOI `10.3897/folmed.68.e184141`).
* **Perhitungan yang menghubungkan bukti (dapat direproduksi):** 28 − 21,15 = 6,85 kg (selisih ambang pria); 18 − 14,34 = 3,66 kg (wanita); selisih antar-alat 9,44 kg > 6,85 kg. Inilah dasar pernyataan bahwa galat alat dapat melebihi selisih teori.
* **Judul diperbarui** menjadi menonjolkan lebar pegangan yang dapat disetel + karakterisasi galat (bukan "berbiaya rendah").
* **Yang masih terbuka:** EWGSOP2, teks ASHT, PDF primer AWGS 2019, dan artikel asli Bland–Altman (1986) belum dibuka — semua ditandai `[verifikasi]`. Tidak ada DOI atau angka yang dikarang.
* **Detail lengkap:** `KANDIDAT_TA_PKMKC.md` §0b, §2.1–§2.11.

---

#### 8. Catatan Sesi 2026-12-03 — Uji Ulang Kritis `IDEA-073` & Akar Masalah Sebenarnya
* **Pertanyaan pengguna:** "kenapa harus IDEA-073, memang sebelumnya tidak ada?" Hasil penelusuran **membantah klaim saya sendiri** dan dicatat terbuka di `KANDIDAT_TA_PKMKC.md` §7.0b–7.0d.
* **Koreksi 1 — "belum ada" itu salah sebagian.** Instrumentasi otomatis uji berdiri-duduk **sudah ada dan tervalidasi**:
  * Kamera kedalaman untuk FTSS otomatis, validitas konkuren **r = 0,813** vs terapis tersamar (DOI `10.1177/09287329261445778`).
  * Markerless 2D RGB untuk skor otomatis termasuk 5× sit-to-stand, ICC **0,781–0,972** (DOI `10.3791/73504`).
  * Platform multi-modal instrumentasi 83 lansia komunitas (DOI `10.3390/geriatrics11060158`).
  * MAISE estimasi torsi sendi dari kamera (DOI `10.1186/s12984-026-01962-3`).
  * Tinjauan 35 studi IMU transisi postural (DOI `10.3390/s26216808`).
  * **Yang benar-benar belum ada:** perangkat tiga-uji tanpa kamera, tanpa laptop, < ~Rp 2,5 jt, dioperasikan kader, tervalidasi khusus protokol AWGS 2019. Klaim harus dipersempit ke situ.
* **Koreksi 2 — hambatan utama BUKAN perangkat.** Survei 353 dokter: hanya **39,1%** mau melakukan skrining sarkopenia meski rekomendasinya kuat; hambatan yang dilaporkan adalah **biaya dan kurangnya pengetahuan** (DOI `10.47895/amp.v60i15.13689`). Hambatan sistemik (alat, pembiayaan, tenaga kerja, budaya, kepatuhan) juga terdokumentasi (DOI `10.3389/fpubh.2026.1913349`).
* **Konsekuensi:** `IDEA-068` maupun `IDEA-073` **tidak menjawab hambatan nomor satu**. Framing yang masih bertahan untuk `IDEA-073` hanyalah: alat menjual **keputusan**, bukan angka — sehingga ikut mengurangi beban pengetahuan, bukan hanya beban alat.
* **Akar masalah (rumusan final):** skrining sarkopenia tidak berjalan bukan karena tiada alat, melainkan karena (1) ambang batas masih diperdebatkan, (2) 39,1% dokter mau skrining dengan hambatan biaya & pengetahuan, dan (3) di posyandu tiada alat, tiada waktu, kader tak terlatih untuk tiga uji AWGS.
* **Wood:** alat baru hanya bernilai bila mengurangi beban pengetahuan (mengeluarkan keputusan) dan beban waktu (mengukur otomatis). Keduanya harus **diuji**, bukan diklaim.
* **Status tetap `DRAFT`**; belum ada 4 Tes penuh. Ringkasan kandidat di §1 diperbarui (073 masuk, 068 diturunkan vonis untuk PKM-KC).

