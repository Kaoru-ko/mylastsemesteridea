#!/usr/bin/env python3
# Append IDEA-068..072 (TA candidates inspired by the PKM-KC corpus, budget-capped)
# and regenerate reports. Run from repo root: python -I _tools/add_ideas_068_072.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import merge_remote_ideation as m

NEW = [
    {
        "IDEA-ID": "IDEA-068",
        "Tema": "Kesehatan / Geriatri",
        "Judul": "Rancang Bangun Dinamometer Genggam dengan Lebar Pegangan Disetel dan Karakterisasi Galat untuk Skrining Sarkopenia Lansia Indonesia",
        "Status": "DRAFT",
        "Iterasi": "0/3",
        "Sync_State": "SYNCED",
        "Ref_Terkait": "AWGS 2019 (Chen 2020, JAMDA); Setiati 2025 (Front Med); Halilintar 2026 (Belitung Nurs J)",
        "Konteks_Masalah_Kontribusi": (
            "Bukan 'belum ada alat murah' - Camry terbukti r=0,97-0,99 vs Jamar. Celahnya: lebar pegangan tidak dapat disetel "
            "(menurunkan reliabilitas), tidak ada kalibrasi lapangan tertelusur, dan galat belum dikarakterisasi untuk lansia "
            "Indonesia, sementara ambang batasnya sedang direvisi (28/18 kg AWGS vs 21,15/14,34 kg usulan Indonesia)."),
        "Evidence_Log_Terkini": (
            "[Iterasi 0 - DRAFT + DATA]: Data dari abstrak Europe PMC: possible sarcopenia Indonesia 51,1% (n=1.598, ILAS 2023, "
            "DOI 10.33546/bnj.4368); ambang Indonesia 21,15/14,34 kg (DOI 10.3389/fmed.2025.1536848); GripAble = 63,3% Jamar, "
            "beda 9,44 kg (DOI 10.1177/17589983251322537); Camry r=0,97/0,99 (DOI 10.1016/j.jham.2025.100291) - artinya klaim "
            "'belum ada alat murah' SALAH; lebar pegangan tetap menurunkan reliabilitas (DOI 10.1177/17589983251347238); "
            "lebar 4-7 cm mengubah gaya (DOI 10.1177/001872089303500311). Estimasi komponen Rp 1,26 jt. "
            "Judul dipangkas ke 16 kata (batas PKM 20). Belum dievaluasi 4 Tes."),
        "Unblock_Trigger_Reeval_Ref": (
            "Menunggu 4 Tes Kegagalan. Prasyarat: izin komite etik + akses subjek lansia; PDF primer AWGS 2019 dan protokol ASHT "
            "diperoleh; dinamometer referensi tersedia untuk Bland-Altman; anak timbangan kelas M1/M2 tersedia."),
    },
    {
        "IDEA-ID": "IDEA-069",
        "Tema": "Kesehatan / Fungsi Paru",
        "Judul": "Rancang Bangun Spirometer Portabel Berbasis Sensor Tekanan Diferensial untuk Pengukuran FEV1, FVC, dan Rasio FEV1/FVC dengan Validasi Volumetrik",
        "Status": "DRAFT",
        "Iterasi": "0/3",
        "Sync_State": "SYNCED",
        "Ref_Terkait": "ATS/ERS Standardisation of Spirometry (verifikasi); kalibrasi volumetrik syringe",
        "Konteks_Masalah_Kontribusi": (
            "Spirometer klinis mahal dan langka di FKTP; alat mandiri murah tidak memenuhi kriteria keberterimaan manuver sehingga "
            "hasilnya tidak dapat dipakai untuk keputusan."),
        "Evidence_Log_Terkini": (
            "[Iterasi 0 - DRAFT]: Kandidat TA dari pola pkmKC.txt (NEUMASCOPE baris 100; skrining napas baris 60). "
            "Estimasi komponen Rp 1,51 jt. Validasi: kalibrasi volumetrik injeksi udara terukur. "
            "Batasan dinyatakan: tanpa nilai prediksi populasi Indonesia; TIDAK menegakkan diagnosis. Belum dievaluasi 4 Tes."),
        "Unblock_Trigger_Reeval_Ref": (
            "Menunggu 4 Tes Kegagalan. Prasyarat: izin etik; akses spirometer referensi (ideal) atau kesediaan membatasi klaim "
            "pada akurasi volumetrik; teks ATS/ERS diperoleh."),
    },
    {
        "IDEA-ID": "IDEA-070",
        "Tema": "Manufaktur / Pengujian Material",
        "Judul": "Rancang Bangun Alat Uji Tarik Mini Berbiaya Rendah Berbasis Load Cell dan Motor Stepper untuk Karakterisasi Kekuatan Spesimen Cetak 3D",
        "Status": "DRAFT",
        "Iterasi": "0/3",
        "Sync_State": "SYNCED",
        "Ref_Terkait": "ASTM D638, ASTM D2990, ISO 527 (verifikasi); kalibrasi beban mati",
        "Konteks_Masalah_Kontribusi": (
            "UTM berharga ratusan juta sehingga lab kecil/SMK tidak dapat menguji; kualitas cetak 3D dinilai visual, bukan mekanis. "
            "Pola paling langsung dari judul pkmKC.txt baris 13 (alat karakterisasi polimer terjangkau)."),
        "Evidence_Log_Terkini": (
            "[Iterasi 0 - DRAFT]: Kandidat TA. Estimasi komponen Rp 2,24 jt (paling dekat plafon). "
            "Validasi: beban mati + dial indicator + uji silang UTM sekali. Risiko: kekakuan rangka & backlash leadscrew. "
            "Belum dievaluasi 4 Tes."),
        "Unblock_Trigger_Reeval_Ref": (
            "Menunggu 4 Tes Kegagalan. Prasyarat: akses bengkel/rangka kaku; akses UTM minimal sekali untuk uji silang; "
            "teks ASTM D638 diperoleh."),
    },
    {
        "IDEA-ID": "IDEA-071",
        "Tema": "Agrikultur / Sensor Optik",
        "Judul": "Rancang Bangun Klorofilmeter Optik Dua Panjang Gelombang Berbiaya Rendah dengan Kompensasi Hamburan untuk Estimasi Indeks Klorofil Daun",
        "Status": "DRAFT",
        "Iterasi": "0/3",
        "Sync_State": "SYNCED",
        "Ref_Terkait": "Metode ekstraksi klorofil (Arnon/DMSO, verifikasi); spektrofotometer lab",
        "Konteks_Masalah_Kontribusi": (
            "Penilaian status nitrogen bergantung pada warna daun (subjektif) atau klorofilmeter komersial yang mahal; "
            "daun bukan larutan sehingga wajib koreksi hamburan dengan kanal referensi NIR."),
        "Evidence_Log_Terkini": (
            "[Iterasi 0 - DRAFT]: Kandidat TA dari pola pkmKC.txt (CERCO-SMART baris 66; AGRIVISION baris 123). "
            "Estimasi komponen Rp 1,41 jt + bahan habis lab. Validasi: kurva kalibrasi terhadap ekstraksi klorofil. "
            "Risiko utama: ketergantungan total pada akses spektrofotometer. Belum dievaluasi 4 Tes."),
        "Unblock_Trigger_Reeval_Ref": (
            "Menunggu 4 Tes Kegagalan. Prasyarat: akses spektrofotometer + izin pelarut; protokol ekstraksi dan komoditas uji "
            "ditetapkan; jumlah ulangan biologis direncanakan."),
    },
    {
        "IDEA-ID": "IDEA-072",
        "Tema": "Energi / Uji Kinerja Termal",
        "Judul": "Rancang Bangun Rig Uji Kinerja Termal Kompor Biomassa Rumah Tangga Berbasis Neraca Massa dan Energi untuk Pengukuran Efisiensi yang Dapat Diulang",
        "Status": "DRAFT",
        "Iterasi": "0/3",
        "Sync_State": "SYNCED",
        "Ref_Terkait": "Water Boiling Test (verifikasi); ISO 19867-1 (verifikasi); neraca massa-energi",
        "Konteks_Masalah_Kontribusi": (
            "Klaim 'kompor lebih hemat' tidak didukung angka yang dapat diulang; WBT manual bergantung pelaksana. "
            "Rig mengotomatisasi pencatatan massa bahan bakar, massa air, dan suhu."),
        "Evidence_Log_Terkini": (
            "[Iterasi 0 - DRAFT]: Kandidat TA dari pola pkmKC.txt (gasifier sekam baris 79; ADEM pendinginan pasif baris 111). "
            "Estimasi komponen Rp 1,61 jt. Validasi: uji keterulangan + perbandingan dua kompor + cek neraca energi. "
            "Paling mandiri (tanpa etik/lab khusus); kebaruan paling rendah. Belum dievaluasi 4 Tes."),
        "Unblock_Trigger_Reeval_Ref": (
            "Menunggu 4 Tes Kegagalan. Prasyarat: ruang uji berventilasi + APD; neraca 1 g dan termokopel terkalibrasi; "
            "akses oven untuk kadar air bahan bakar; teks WBT/ISO 19867-1 diperoleh."),
    },
    {
        "IDEA-ID": "IDEA-073",
        "Tema": "Kesehatan / Geriatri",
        "Judul": "Rancang Bangun Stasiun Skrining Tiga Komponen Sarkopenia Berbasis Sensor untuk Lansia di Posyandu",
        "Status": "DRAFT",
        "Iterasi": "0/3",
        "Sync_State": "SYNCED",
        "Ref_Terkait": "AWGS 2019 (Chen 2020): grip <28/18 kg, 5x chair stand >=12 s, 6 m walk <1,0 m/s",
        "Konteks_Masalah_Kontribusi": (
            "AWGS 2019 mensyaratkan tiga uji fungsional, tetapi posyandu hanya punya tensimeter, timbangan, dan pengukur tinggi; "
            "ketiga uji umumnya tidak dijalankan. Dinamometer murah sudah terbukti akurat (Camry r=0,97-0,99 vs Jamar), dan "
            "instrumentasi berdiri-duduk otomatis juga sudah ada (FTSS depth camera r=0,813), sehingga novelty bukan pada sensor, "
            "melainkan pada: tanpa kamera, tanpa laptop, <~Rp 2,5 jt, dioperasikan kader, dan mengeluarkan KEPUTUSAN rujukan "
            "(mengurangi beban pengetahuan) alih-alih angka mentah."),
        "Evidence_Log_Terkini": (
            "[Iterasi 0 - DRAFT]: Kandidat alternatif yang lebih kuat untuk PKM-KC. Tiga komponen AWGS dari abstrak Chen 2020 "
            "(DOI 10.1016/j.jamda.2019.12.012). Estimasi komponen Rp 2,12 jt; tiap item < Rp 1 jt (patuh aturan RAB PKM). "
            "Ground truth: beban mati untuk gaya, video 60 fps untuk waktu, meteran untuk jarak. "
            "Risiko: sensor IR lintasan 6 m rawan salah picu. Belum dievaluasi 4 Tes. "
            "[Iterasi 0 - UJI ULANG KRITIS]: klaim 'belum ada' SALAH SEBAGIAN. Instrumentasi otomatis uji berdiri-duduk sudah "
            "tervalidasi: depth camera FTSS r=0,813 vs terapis (DOI 10.1177/09287329261445778); markerless 2D RGB ICC 0,781-0,972 "
            "(DOI 10.3791/73504); platform multi-modal 83 lansia (DOI 10.3390/geriatrics11060158). Celah yang sah hanya: tanpa kamera, "
            "tanpa laptop, <~Rp 2,5 jt, dioperasikan kader, tervalidasi protokol AWGS 2019. Hambatan utama nyatanya BUKAN perangkat: "
            "hanya 39,1% dokter mau skrining, hambatan biaya & pengetahuan (DOI 10.47895/amp.v60i15.13689). Framing yang bertahan: "
            "alat menjual KEPUTUSAN bukan angka (mengurangi beban pengetahuan) + pengukuran waktu otomatis (beban waktu)."),
        "Unblock_Trigger_Reeval_Ref": (
            "Menunggu 4 Tes Kegagalan. Prasyarat: izin etik + subjek lansia; lintasan 6 m datar; beban mati M1/M2; "
            "kamera 60 fps untuk ground truth waktu; verifikasi PDF primer AWGS 2019."),
    },
]


def main():
    rows = m.read_csv(m.REMOTE_CSV)
    ids = {n["IDEA-ID"] for n in NEW}
    rows = [r for r in rows if r["IDEA-ID"] not in ids]
    rows.extend(NEW)
    rows.sort(key=lambda r: int(r["IDEA-ID"].split("-")[1]))
    m.write_csv(rows)
    m.write_txt(rows)
    m.write_xlsx(rows)
    print("Total:", len(rows))
    print("Counts:", m.counts(rows))


if __name__ == "__main__":
    main()