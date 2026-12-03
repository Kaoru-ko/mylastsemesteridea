#!/usr/bin/env python3
# Append IDEA-063..067 (computer-network instrumentation candidates) and regenerate reports.
# Run from repo root: python -I _tools/add_ideas_063_067.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import merge_remote_ideation as m

NEW = [
    {
        "IDEA-ID": "IDEA-063",
        "Tema": "Jaringan Komputer / Kabel (L1)",
        "Judul": "LINEFINDER: Alat Lokalisasi Gangguan dan Pengukur Panjang Kabel LAN Berbasis Time-Domain Reflectometry dengan Wiremap Otomatis untuk Teknisi Jaringan Skala Kecil",
        "Status": "EVALUATING",
        "Iterasi": "0/3",
        "Sync_State": "SYNCED",
        "Ref_Terkait": "Prinsip TDR (d = v*t/2, reflection coefficient); TIA-568/ISO 11801 (verifikasi)",
        "Konteks_Masalah_Kontribusi": (
            "Tester LAN murah hanya menyatakan lulus/gagal sehingga teknisi harus membongkar jalur untuk mencari titik putus; "
            "certifier yang memberi jarak gangguan berharga puluhan juta. Alat mengirim pulsa dan menghitung waktu pantul untuk "
            "melaporkan jarak gangguan dalam meter, polaritas pantul (open vs short), plus wiremap 8 pin."),
        "Evidence_Log_Terkini": (
            "[Iterasi 0 - EVALUATING]: Tes 4 terpenuhi sebagian — rumus d = v*t/2, velocity factor (~0,66) dan polaritas pantul "
            "open/short sudah dibaca dari sumber (bukan dikarang). Hitungan sendiri: sampler 10 ns -> resolusi ~1 m; 1 ns -> ~0,1 m. "
            "Tes 2: pembeda vs tester kontinuitas murah adalah keluaran jarak, bukan biner. Tes 3: butuh drum kabel dengan panjang "
            "terukur dan osiloskop/sampler cepat."),
        "Unblock_Trigger_Reeval_Ref": (
            "(1) Drum kabel dengan panjang terukur (mis. 5/20/50/100 m) sebagai ground truth; (2) sampler/TDC dengan rise time "
            "memadai dan spesifikasinya terdokumentasi; (3) verifikasi parameter TIA-568/ISO 11801 yang akan diklaim; "
            "(4) velocity factor per jenis kabel dari datasheet pabrikan."),
    },
    {
        "IDEA-ID": "IDEA-064",
        "Tema": "Jaringan Komputer / Daya (L1)",
        "Judul": "POECHECK: Analisis Penyaluran Daya Power over Ethernet Berbasis Pengukuran Tegangan-Arus dan Resistansi Pasangan Kabel untuk Memprediksi Sisa Panjang Kabel Maksimum per Kelas 802.3af/at/bt",
        "Status": "EVALUATING",
        "Iterasi": "0/3",
        "Sync_State": "SYNCED",
        "Ref_Terkait": "IEEE 802.3af/at/bt (PSE/PD voltage, class, detection 25 kOhm); TIA-568 (verifikasi)",
        "Konteks_Masalah_Kontribusi": (
            "Kamera IP dan access point sering reboot atau mati pada kabel panjang karena jatuh tegangan tidak pernah diukur; "
            "pemasang hanya tahu 'kabelnya 30 meter'. Alat mengukur tegangan PSE, arus, dan resistansi loop pasangan kabel, lalu "
            "menghitung sisa anggaran tegangan sebelum PD menyentuh batas minimum kelasnya."),
        "Evidence_Log_Terkini": (
            "[Iterasi 0 - EVALUATING]: Tes 4 sebagian terpenuhi — angka PSE/PD per kelas (af 44-57 V/12,95 W; at 50-57 V/25,5 W; "
            "bt 52-57 V) dan resistansi pasangan maksimum (20 Ohm Cat3, 12,5 Ohm Cat5) sudah dibaca dari sumber. Hitungan sendiri: "
            "12,5 Ohm x 0,6 A = 7,5 V, konsisten dengan PSE min 50 V -> PD min 42,5 V. Tes 2: pembeda vs USB power meter adalah "
            "keluaran 'sisa panjang kabel', bukan sekadar watt."),
        "Unblock_Trigger_Reeval_Ref": (
            "(1) Verifikasi teks IEEE 802.3af/at/bt yang diacu (bukan ringkasan sekunder); (2) resistansi per meter kabel dari "
            "datasheet pabrikan; (3) sumber PoE dan PD nyata (kamera/AP) untuk uji beban; (4) DMM terkalibrasi sebagai referensi."),
    },
    {
        "IDEA-ID": "IDEA-065",
        "Tema": "Jaringan Komputer / Serat Optik (L1)",
        "Judul": "LINKBUDGET: Verifikator Anggaran Redaman Tautan FTTH/GPON Berbasis Pengukur Daya Optik dan Kalkulasi Kelas G.984 untuk Validasi Pemasangan ONT",
        "Status": "EVALUATING",
        "Iterasi": "0/3",
        "Sync_State": "SYNCED",
        "Ref_Terkait": "ITU-T G.984 (kelas redaman B+/C+); loss splitter 10log10(N); IEC 61300-3-4 (verifikasi)",
        "Konteks_Masalah_Kontribusi": (
            "Pemasangan FTTH dinyatakan 'berhasil' bila ONT menyala, padahal daya terima bisa berada di tepi anggaran redaman dan "
            "baru gagal saat hujan atau saat pelanggan bertambah. Alat mengukur daya optik terima dan menghitung sisa anggaran "
            "terhadap kelas G.984 dengan memperhitungkan loss splitter, sambungan, dan konektor."),
        "Evidence_Log_Terkini": (
            "[Iterasi 0 - EVALUATING]: Tes 4 sebagian terpenuhi — kelas redaman A 5-20 dB, B 10-25 dB, B+ 13-28 dB, C 15-30 dB, "
            "C+ 17-32 dB, D 20-35 dB serta splitter 16-64 pelanggan sudah dibaca dari sumber. Hitungan sendiri: loss ideal splitter "
            "1:32 = 10log10(32) = 15,05 dB, sehingga sisa anggaran kelas B+ (28 dB) untuk serat ~12,95 dB. Tes 2: risiko tinggi "
            "karena optical power meter adalah komoditas murah; pembeda wajib pada kalkulasi anggaran + prediksi margin, bukan "
            "pada pembacaan dBm."),
        "Unblock_Trigger_Reeval_Ref": (
            "(1) OPM terkalibrasi + sumber optik stabil sebagai referensi; (2) verifikasi teks ITU-T G.984 dan rugi splitter "
            "pabrikan; (3) akses jaringan FTTH/ODP nyata atau simulator redaman (atenuator); (4) bukti bahwa pembeda kalkulasi "
            "margin tidak tergantikan aplikasi gratis."),
    },
    {
        "IDEA-ID": "IDEA-066",
        "Tema": "Jaringan Komputer / Kinerja (L2-L3)",
        "Judul": "NETBENCH: Alat Uji Kinerja Ethernet Portabel Berbasis Metodologi RFC 2544 (Throughput, Latency, Frame Loss, Back-to-Back) dengan Penanda Waktu Perangkat",
        "Status": "EVALUATING",
        "Iterasi": "0/3",
        "Sync_State": "SYNCED",
        "Ref_Terkait": "RFC 2544 (verifikasi); IEEE 1588 PTP (verifikasi); IEEE 802.3 (verifikasi)",
        "Konteks_Masalah_Kontribusi": (
            "Serah terima instalasi LAN/ISP biasanya dibuktikan dengan 'sudah bisa ping dan browsing', bukan angka. Alat portabel "
            "menjalankan empat uji baku (throughput, latency, frame loss rate, back-to-back) dengan penanda waktu perangkat "
            "sehingga hasilnya dapat diulang dan dibandingkan antar-pemasangan."),
        "Evidence_Log_Terkini": (
            "[Iterasi 0 - EVALUATING]: Tes 4 BELUM terpenuhi — halaman RFC 2544 tidak dapat diakses (404) sehingga isi metodologi "
            "belum terverifikasi dan hanya dikenal dari pengetahuan umum; angka apa pun belum boleh diklaim. Tes 2: pembeda vs "
            "aplikasi iperf di laptop adalah akurasi penanda waktu dan portabilitas, yang harus dibuktikan dengan uji repeatability. "
            "Tes 3: realistis bila memakai modul Ethernet ber-*hardware timestamp*."),
        "Unblock_Trigger_Reeval_Ref": (
            "(1) Teks RFC 2544 dan IEEE 1588 diperoleh dan dibaca; (2) modul NIC dengan hardware timestamping tersedia; "
            "(3) jalur uji dengan delay terukur (fiber spool/atenuator) sebagai referensi latensi; (4) bukti repeatability "
            "pengukuran pada kondisi identik."),
    },
    {
        "IDEA-ID": "IDEA-067",
        "Tema": "Jaringan Komputer / Nirkabel (L1-L2)",
        "Judul": "SIGFINDER: Sistem Lokalisasi Sumber Gangguan Wi-Fi Berbasis Pemindaian RSSI Multi-Titik dan Antena Direksional untuk Audit Kanal 2,4/5 GHz",
        "Status": "EVALUATING",
        "Iterasi": "0/3",
        "Sync_State": "SYNCED",
        "Ref_Terkait": "Rencana kanal 2,4 GHz (1/6/11, spasi 25 MHz); FSPL (hitungan sendiri); IEEE 802.11 (verifikasi)",
        "Konteks_Masalah_Kontribusi": (
            "Aplikasi ponsel dapat menampilkan RSSI dan kanal, tetapi tidak dapat menunjukkan dari mana interferensi berasal; "
            "hasilnya admin jaringan hanya memindahkan kanal secara coba-coba. Alat memindai RSSI di beberapa titik dengan antena "
            "direksional dan mengestimasi posisi pemancar pengganggu, lalu menyusun rencana kanal non-tumpang-tindih."),
        "Evidence_Log_Terkini": (
            "[Iterasi 0 - EVALUATING]: Tes 4 sebagian terpenuhi — spasi kanal 1/6/11 (25 MHz, okupansi DSSS 22 MHz) dan sifat kanal "
            "5 GHz yang bersebelahan tanpa tumpang tindih sudah dibaca dari sumber; FSPL dihitung sendiri (2.437 GHz, 1 m ~ 40,2 dB). "
            "Tes 2: risiko SOLUTION_FAILURE tinggi karena aplikasi gratis sudah memberi RSSI; pembeda wajib pada estimasi POSISI "
            "dengan error terukur, bukan pada tampilan spektrum."),
        "Unblock_Trigger_Reeval_Ref": (
            "(1) AP pengganggu dengan posisi diketahui sebagai ground truth; (2) antena direksional dengan pola radiasi "
            "terdokumentasi; (3) lahan uji dengan denah terukur; (4) kriteria lulus: error lokalisasi dalam meter, bukan klaim "
            "'akurat'."),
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