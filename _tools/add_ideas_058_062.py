#!/usr/bin/env python3
# Append IDEA-058..062 (PKM-KC-inspired functional instruments) and regenerate reports.
# Run from repo root: python -I _tools/add_ideas_058_062.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import merge_remote_ideation as m

NEW = [
    {
        "IDEA-ID": "IDEA-058",
        "Tema": "Konstruksi / Beton",
        "Judul": "Rancang Bangun Maturity Meter Beton Berbasis IoT dengan Sensor Suhu Tertanam dan Perhitungan Nurse-Saul untuk Penentuan Waktu Buka Bekisting",
        "Status": "EVALUATING",
        "Iterasi": "0/3",
        "Sync_State": "SYNCED",
        "Ref_Terkait": "ASTM C1074 (maturity method, verifikasi); SNI 2847 (verifikasi)",
        "Konteks_Masalah_Kontribusi": (
            "Waktu bongkar bekisting masih ditentukan umur kalender (7/14/28 hari), sehingga bongkar bisa terlalu dini "
            "(risiko retak/defleksi) atau terlalu lama (biaya). Alat menghitung maturity index dari riwayat suhu aktual beton "
            "dan mengonversinya menjadi perkiraan kuat tekan."),
        "Evidence_Log_Terkini": (
            "[Iterasi 0 - EVALUATING]: Tes 1 lolos konseptual (waktu bongkar berbasis umur, bukan kekuatan aktual). "
            "Tes 2: pembeda vs maturity meter komersial adalah biaya + logging multi-titik, tetapi konsep hanya sah bila "
            "kurva kalibrasi maturity-kuat tekan dibuat per mix design, bukan generik. Tes 3: butuh lab beton, cetak silinder, "
            "dan mesin uji tekan. Tes 4: datum temperature dan formula wajib mengikuti ASTM C1074 yang diverifikasi."),
        "Unblock_Trigger_Reeval_Ref": (
            "(1) Akses lab beton + mesin uji tekan untuk kurva kalibrasi per mix design; (2) verifikasi edisi ASTM C1074 dan "
            "datum temperature yang dipakai; (3) izin penanaman sensor pada benda uji/elemen cor; (4) definisi metrik validasi "
            "(selisih estimasi vs kuat tekan aktual)."),
    },
    {
        "IDEA-ID": "IDEA-059",
        "Tema": "Pangan / Pengeringan",
        "Judul": "Rancang Bangun Alat Ukur Aktivitas Air (aw) Portabel Berbasis Sensor Kelembapan Kapasitif dan Ruang Kesetimbangan Termostat untuk Prediksi Umur Simpan Pangan Kering",
        "Status": "EVALUATING",
        "Iterasi": "0/3",
        "Sync_State": "SYNCED",
        "Ref_Terkait": "ASTM E104 (standar RH larutan garam jenuh, verifikasi); ISO 21807 (verifikasi)",
        "Konteks_Masalah_Kontribusi": (
            "Umur simpan pangan kering (brem, kerupuk, dendeng, tepung) ditentukan aktivitas air, bukan kadar air, sementara "
            "produsen skala kecil umumnya hanya mengukur kadar air. Alat menyeimbangkan RH ruang tertutup dengan sampel lalu "
            "menghitung aw = ERH/100."),
        "Evidence_Log_Terkini": (
            "[Iterasi 0 - EVALUATING]: Tes 1: kebutuhan nyata secara teknis (ambang mutu mikrobiologi memakai aw), tetapi "
            "urgensi pada produsen sasaran belum berbukti lapangan. Tes 2: pembeda vs aw meter komersial adalah biaya, namun "
            "akurasi kapasitif (~0,015 aw) harus dibuktikan cukup untuk keputusan mutu. Tes 3: dapat dibangun dan diuji "
            "in-house memakai larutan garam jenuh sebagai standar RH. Tes 4: nilai aw garam jenuh wajib dikutip dari sumber "
            "primer, bukan diasumsikan."),
        "Unblock_Trigger_Reeval_Ref": (
            "(1) Nilai aw larutan garam jenuh pada suhu kerja dari sumber primer; (2) neraca 0,001 g dan kestabilan suhu ruang "
            "ukur; (3) sampel produk kering nyata + metode banding (oven/kadar air); (4) bukti kebutuhan dari produsen sasaran."),
    },
    {
        "IDEA-ID": "IDEA-060",
        "Tema": "Sanitasi / Mikrobiologi Air",
        "Judul": "Rancang Bangun Inkubator Portabel 35 C Berbasis Peltier dengan Pembaca Kekeruhan Tabung dan Skoring MPN Otomatis untuk Uji Coliform Air",
        "Status": "EVALUATING",
        "Iterasi": "0/3",
        "Sync_State": "SYNCED",
        "Ref_Terkait": "Metode MPN baku (verifikasi); baku mutu air minum Permenkes (verifikasi)",
        "Konteks_Masalah_Kontribusi": (
            "Uji coliform metode MPN memerlukan inkubasi 35 +/- 0,5 C selama 24-48 jam dan pembacaan tabung manual; di lapangan "
            "tidak tersedia inkubator. Alat menggabungkan inkubasi terkontrol, pembacaan kekeruhan tabung, dan skoring MPN otomatis."),
        "Evidence_Log_Terkini": (
            "[Iterasi 0 - EVALUATING]: Tes 2 paling berisiko: inkubator telur/reptil murah sudah dapat menahan 37 C, sehingga "
            "pembeda wajib berada pada keseragaman suhu terverifikasi multi-titik dan otomatisasi pembacaan/skoring MPN, bukan "
            "pada fungsi inkubasi saja. Tes 3: butuh lab mikrobiologi, media, dan kontrol. Tes 4: suhu dan waktu inkubasi harus "
            "mengikuti metode baku, bukan angka asumsi."),
        "Unblock_Trigger_Reeval_Ref": (
            "(1) Akses lab mikrobiologi + media dan kontrol positif/negatif; (2) verifikasi metode MPN baku yang diacu (suhu, "
            "waktu, jumlah tabung); (3) uji keseragaman suhu ruang inkubasi multi-titik; (4) skema pembacaan kekeruhan yang "
            "tervalidasi terhadap pembacaan visual analis."),
    },
    {
        "IDEA-ID": "IDEA-061",
        "Tema": "Air Minum / Desinfeksi UV",
        "Judul": "Rancang Bangun Reaktor Desinfeksi UV-C dengan Verifikasi Dosis Real-Time Berbasis Sensor Iradiansi dan Logging untuk Depot Air Minum Isi Ulang",
        "Status": "EVALUATING",
        "Iterasi": "0/3",
        "Sync_State": "SYNCED",
        "Ref_Terkait": "Panduan desinfeksi UV (verifikasi); NSF/ANSI 55 (verifikasi)",
        "Konteks_Masalah_Kontribusi": (
            "Lampu UV-C di depot air minum melemah seiring jam pakai tanpa indikator, sehingga dosis (mJ/cm2) tidak pernah "
            "diketahui. Reaktor mencatat iradiansi, waktu kontak, dan akumulasi dosis, lalu memberi alarm penggantian lampu."),
        "Evidence_Log_Terkini": (
            "[Iterasi 0 - EVALUATING]: Tes 1: kewajiban desinfeksi pada depot air minum ada, tetapi bukti kegagalan lapangan "
            "belum dikumpulkan. Tes 2: pembeda vs lampu UV pasif adalah bukti dosis tercatat, bukan klaim. Tes 3: perlu mitra "
            "depot dan radiometer UV-C terkalibrasi. Tes 4: hubungan iradiansi-waktu-dosis dan persyaratan alat ukur harus "
            "dikutip dari standar."),
        "Unblock_Trigger_Reeval_Ref": (
            "(1) Mitra depot air minum isi ulang untuk uji lapangan; (2) radiometer UV-C terkalibrasi sebagai referensi; "
            "(3) verifikasi standar dosis/alat yang diacu; (4) metode uji efektivitas (biodosimetri atau uji coliform) yang "
            "disetujui lab."),
    },
    {
        "IDEA-ID": "IDEA-062",
        "Tema": "Kemasan Pangan / Uji Tak Rusak",
        "Judul": "Rancang Bangun Alat Uji Kebocoran Kemasan Fleksibel Metode Vacuum Decay Berbasis Sensor Tekanan Diferensial untuk UMKM Pangan",
        "Status": "EVALUATING",
        "Iterasi": "0/3",
        "Sync_State": "SYNCED",
        "Ref_Terkait": "ASTM F2338 (vacuum decay, verifikasi); ASTM D3078 (bubble emission, verifikasi)",
        "Konteks_Masalah_Kontribusi": (
            "Kebocoran mikro pada kemasan sachet/vakum UMKM memperpendek umur simpan dan tidak terdeteksi secara visual. Alat "
            "mengukur laju kenaikan tekanan pada ruang vakum sebagai indikator kebocoran secara kuantitatif dan tak rusak."),
        "Evidence_Log_Terkini": (
            "[Iterasi 0 - EVALUATING]: Tes 1: kerusakan kemasan penyebab umum komplain, tetapi data lapangan UMKM belum ada. "
            "Tes 2: pembeda vs uji gelembung manual adalah kuantitatif dan non-destruktif, namun sensitivitas harus dibuktikan "
            "terhadap kebocoran terkalibrasi. Tes 3: butuh standar kebocoran (orifice mikro) atau sampel cacat terkontrol. "
            "Tes 4: ambang dan prosedur wajib mengikuti ASTM F2338/D3078 yang diverifikasi."),
        "Unblock_Trigger_Reeval_Ref": (
            "(1) Standar kebocoran terkalibrasi (orifice mikro) atau sampel cacat terkontrol; (2) verifikasi ASTM F2338/D3078 "
            "dan batas sensitivitas yang diklaim; (3) akses UMKM pangan dengan ragam kemasan; (4) uji banding terhadap metode "
            "gelembung sebagai ground truth."),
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