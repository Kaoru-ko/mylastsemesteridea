#!/usr/bin/env python3
# Audit 2026-12-04: mark IDEA-068..073 as FAILED_ARCHIVED with MISTAKE-009..014,
# and add IDEA-075 (hermetic bag CO2 leak monitoring) as a replacement DRAFT.
# Run from repo root: python -I _tools/audit_068_073.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import merge_remote_ideation as m

ARCHIVE = {
    "IDEA-068": ("MISTAKE-009", "Dinamometer genggam untuk skrining sarkopenia",
                 "Dinamometer murah sudah ada dan akurat: Camry r=0,97 (dominan) dan 0,99 (non-dominan) vs Jamar "
                 "(DOI 10.1016/j.jham.2025.100291). Klaim 'belum ada alat murah' salah, sehingga pembeda harga gugur."),
    "IDEA-069": ("MISTAKE-010", "Spirometer portabel FEV1/FVC berbiaya rendah",
                 "Rancangan identik sudah dipublikasikan: 'A frugal arduino-based spirometer' memakai Arduino + sensor "
                 "tekanan diferensial + Venturi 3D print, FEV1 ICC 0,97 vs spirometer CE (DOI 10.3389/fbioe.2025.1664127). "
                 "Preprint serupa juga ada (DOI 10.21203/rs.3.rs-6812011/v1)."),
    "IDEA-070": ("MISTAKE-011", "Alat uji tarik mini untuk spesimen cetak 3D",
                 "Rancangan hampir identik sudah dipublikasikan: 'Economically viable electromechanical tensile testing "
                 "equipment' memakai Arduino Nano + load cell + displacement sensor + motorized linear stage "
                 "(HardwareX 2024, DOI 10.1016/j.ohx.2024.e00546). Perangkat mikro-kompresi <USD 1500 juga ada "
                 "(DOI 10.1016/j.ohx.2025.e00738)."),
    "IDEA-071": ("MISTAKE-012", "Klorofilmeter optik dua panjang gelombang",
                 "Detektor low-cost CabD dengan 650/700/900 nm mencapai akurasi 93,86%/90,24% in situ "
                 "(DOI 10.3389/fpls.2026.1887710); PhotoFolia smartphone MAE 1,2 unit SPAD. Celah 'hanya alat mahal' gugur."),
    "IDEA-072": ("MISTAKE-013", "Rig uji efisiensi termal kompor biomassa (WBT)",
                 "Pencarian khusus tidak menemukan satu pun dokumen pendukung untuk celah yang diklaim; ide hanya "
                 "menyentuh satu besaran dan tidak punya dasar celah yang dinyatakan sumber. Gugur karena "
                 "ketiadaan bukti, bukan karena ada bukti kegagalan."),
    "IDEA-073": ("MISTAKE-014", "Stasiun skrining tiga komponen sarkopenia AWGS",
                 "Instrumentasi otomatis uji berdiri-duduk sudah tervalidasi: depth camera FTSS r=0,813 vs terapis "
                 "tersamar (DOI 10.1177/09287329261445778); markerless 2D RGB ICC 0,781-0,972 (DOI 10.3791/73504); "
                 "platform multi-modal 83 lansia (DOI 10.3390/geriatrics11060158)."),
}

NEW = [
    {
        "IDEA-ID": "IDEA-075",
        "Tema": "Pascapanen / Penyimpanan Hermetik",
        "Judul": "Rancang Bangun Perangkat Pemantau CO2 Berbiaya Rendah untuk Deteksi Dini Kebocoran Kantong Penyimpanan Hermetik Gabah",
        "Status": "DRAFT",
        "Iterasi": "0/3",
        "Sync_State": "SYNCED",
        "Ref_Terkait": "Celah dinyatakan tinjauan (DOI 10.1016/j.heliyon.2025.e42347); NDIR CO2; ISO 19867-1 (tidak dipakai)",
        "Konteks_Masalah_Kontribusi": (
            "Kebocoran kecil kantong hermetik tidak terlihat dari luar, dan penurunan laju kenaikan CO2 adalah tanda paling "
            "awal kegagalan penyimpanan. Tinjauan sistem pemantauan gabah atmosfer termodifikasi MENYATAKAN celah praktis "
            "untuk kantong hermetik diperkaya CO2 (DOI 10.1016/j.heliyon.2025.e42347). Pengguna = pengelola gudang/koperasi "
            "yang punya anggaran dan kewenangan tindak lanjut, berbeda dari IDEA-048 (MISTAKE-008)."),
        "Evidence_Log_Terkini": (
            "[Iterasi 0 - DRAFT]: Kandidat pengganti setelah audit 068-073. Celah TIDAK disimpulkan dari pencarian kosong, "
            "melainkan dinyatakan sumber (DOI 10.1016/j.heliyon.2025.e42347). Estimasi komponen Rp 1,36 jt; tiap item < Rp 1 jt. "
            "Validasi: kalibrasi gas standar + kebocoran terkontrol (lubang jarum terkalibrasi) + uji lapangan kantong utuh vs bocor. "
            "Risiko: waktu pengamatan berminggu-minggu; tidak ada CO2 referensi bersertifikat. Belum dievaluasi 4 Tes."),
        "Unblock_Trigger_Reeval_Ref": (
            "Menunggu 4 Tes Kegagalan. Prasyarat: akses gudang/koperasi penyimpanan hermetik; gas standar CO2 atau sensor "
            "referensi pinjaman; kantong hermetik + gabah untuk uji lapangan; durasi pengamatan memadai; wawancara pengelola gudang."),
    },
]


def main():
    rows = m.read_csv(m.REMOTE_CSV)
    byid = {r["IDEA-ID"]: r for r in rows}
    for rid, (mistake, summary, reason) in ARCHIVE.items():
        r = byid.get(rid)
        if not r:
            continue
        r["Status"] = "FAILED_ARCHIVED"
        r["Ref_Terkait"] = mistake
        r["Evidence_Log_Terkini"] = (
            "[Iterasi 0 - AUDIT 2026-12-04 -> FAILED_ARCHIVED]: %s Lihat %s." % (reason, mistake))
        r["Unblock_Trigger_Reeval_Ref"] = "Lihat %s" % mistake
        r["Sync_State"] = "SYNCED"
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