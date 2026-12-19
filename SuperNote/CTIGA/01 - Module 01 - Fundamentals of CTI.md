# Module 01 - Fundamentals of Cyber Threat Intelligence

> Catatan ini mencakup seluruh **Lesson 1 s.d. Lesson 13** pada Module 01 CTIGA dengan istilah bahasa Inggris asli sesuai standar ujian.

---

## 1. What is Threat Intelligence & Why It Matters (Lesson 1)
**Cyber Threat Intelligence (CTI)** adalah pengetahuan berbasis bukti (*evidence-based knowledge*)—mencakup konteks, mekanisme, indikator, implikasi, dan saran yang dapat ditindaklanjuti (*actionable advice*)—mengenai ancaman siber yang sudah ada maupun yang baru muncul (*emerging threats*).

** Tiga syarat utama agar sesuatu disebut "Intelligence" (bukan sekadar data):**
1. **Relevant (Relevan):** Sesuai dengan profil industri, aset, geografi, dan risiko organisasi.
2. **Timely (Tepat Waktu):** Diterima *sebelum* atau *saat* keputusan pertahanan masih bisa diambil (IOC basi = nilai rendah).
3. **Actionable (Dapat Ditindaklanjuti):** Memberi kejelasan *apa yang harus dilakukan* oleh penerimanya (blokir, *patch*, ubah kebijakan, buat *hunting query*).

**Tujuan Utama CTI:** Mengubah pertahanan organisasi dari **Reactive** (menunggu diserang baru merespons) menjadi **Proactive / Intelligence-Driven** (mengantisipasi ancaman yang paling mungkin menyerang organisasi).

---

## 2. DIKW Pyramid: Data vs Information vs Knowledge vs Intelligence (Lesson 2)
Sering keluar di soal ujian! Pahami urutan transformasinya:

| Level | Definisi | Contoh di Cybersecurity |
| :--- | :--- | :--- |
| **Data** | Fakta mentah yang belum diproses dan belum punya konteks. | Log IP `185.220.101.4`, kumpulan *hash* SHA-256 mentah. |
| **Information** | Data yang sudah diproses, difilter, dan diberi struktur dasar (menjawab *who/what/where/when*). | "`185.220.101.4` terdeteksi melakukan 500x gagal login SSH ke server publik kita pukul 02:00." |
| **Knowledge** | Informasi yang digabung dengan pengalaman, pola historis, atau korelasi. | "IP tersebut merupakan *exit node* Tor yang sering dipakai kelompok *ransomware* X untuk *brute-force* sebelum eksploitasi VPN." |
| **Intelligence** | *Knowledge* yang dianalisis terhadap konteks spesifik organisasi untuk **mendukung pengambilan keputusan (*decision-making*)** dan mengurangi ketidakpastian. | "Kelompok X aktif menargetkan sektor finansial Asia Tenggara minggu ini melalui celah VPN kita yang belum di-*patch*; **rekomendasi:** segera *patch* CVE-XXXX dan blokir akses manajemen VPN dari IP luar negeri." |

> **Kunci Ujian:** Tanpa **analisis + konteks bisnis + dukungan keputusan**, tumpukan data hanyalah *noise*, bukan *intelligence*.

---

## 3. The Intelligence Cycle (Lesson 3)
Siklus berkelanjutan (bukan garis lurus sekali jalan!) yang terdiri dari **6 tahap**:

1. **Planning & Direction (Perencanaan & Arahan):**
   - Tahap **paling krusial**. Menentukan *siapa* stakeholder-nya, *apa* masalah bisnisnya, dan merumuskan **Intelligence Requirements (IR / PIR)**. Jika tahap ini salah, semua tahap berikutnya sia-sia.
2. **Collection (Pengumpulan):**
   - Mengumpulkan data mentah dari sumber internal (log SIEM, EDR, tiket IR) maupun eksternal (OSINT, *commercial feeds*, ISAC, CERT, dark web) sesuai kebutuhan di tahap Direction.
3. **Processing & Exploitation (Pemrosesan):**
   - Mengubah data mentah ke format yang siap dianalisis: *parsing*, normalisasi, *deduplication*, translasi bahasa asing, ekstraksi IOC dari PDF, dekripsi dasar.
4. **Analysis & Production (Analisis & Produksi):**
   - Jantung intelektual CTI: menghubungkan titik-titik (*connecting the dots*), menilai reliabilitas sumber, mengidentifikasi pola/TTP, menilai dampak ke organisasi, dan menulis produk/laporan intelijen.
5. **Dissemination (Penyebaran/Distribusi):**
   - Menyampaikan produk intelijen ke konsumen yang tepat, dalam format yang tepat (PDF eksekutif untuk CISO, STIX/TAXII atau Sigma rule untuk SOC), dengan kontrol klasifikasi yang tepat (mis. **TLP**).
6. **Feedback (Umpan Balik):**
   - Evaluasi dari konsumen: *"Apakah laporan ini menjawab kebutuhan? Apakah terlalu teknis? Apa kebutuhan baru selanjutnya?"* Hasilnya kembali memutar tahap **Planning & Direction**.

---

## 4. Empat Jenis Threat Intelligence (Lesson 4)
Bedakan berdasarkan **Audiens (Consumer)**, **Horizon Waktu**, dan **Isi**:

| Tipe | Audiens Utama | Sifat & Isi | Contoh Output |
| :--- | :--- | :--- | :--- |
| **Strategic** | Board of Directors, C-Suite (CEO, CFO, CISO), Eksekutif | Non-teknis, *high-level*, tren jangka panjang, geopolitik, risiko finansial/bisnis, alokasi anggaran. | Laporan tren ancaman tahunan sektor perbankan & rekomendasi investasi keamanan 3 tahun ke depan. |
| **Operational** | Security Managers, IR Lead, Threat Hunting Lead, Defender Senior | Konteks serangan yang akan/sedang berlangsung (*campaigns*), profil aktor, motivasi, metodologi kampanye. | Laporan kampanye *phishing* grup APT terhadap rantai pasok (*supply chain*) vendor minggu ini. |
| **Tactical** | SOC Lead, Detection Engineers, Defenders, Architects | Fokus pada **TTPs** (*Tactics, Techniques, and Procedures*) penyerang—*bagaimana* mereka beroperasi dan cara mendeteksinya. | Mapping teknik MITRE ATT&CK (`T1059.001` PowerShell) yang dipakai aktor untuk *lateral movement* beserta aturan deteksi. |
| **Technical** | Mesin/Sistem (SIEM, Firewall, EDR), SOC Tier 1 | Indikator teknis spesifik berumur pendek (**IOCs**): IP, domain, URL, file hash. | Feed otomatis daftar hash malware dan IP C2 ke SIEM/Firewall untuk diblokir langsung. |

> **Catatan Jebakan Ujian:** Beberapa literatur terkadang menggabungkan Tactical & Technical, tapi di kurikulum CTIGA **keempatnya dipisah tegas**: **Tactical = TTPs (jangka menengah-panjang)**, sedangkan **Technical = IOCs (jangka pendek/mudah berubah)**.

---

## 5. CTI vs OSINT vs Threat Hunting vs Incident Response (Lesson 5)
- **OSINT (Open-Source Intelligence):** *Metode/sumber pengumpulan* dari informasi publik terbuka (berita, GitHub, media sosial, Shodan, WHOIS). OSINT hanyalah **salah satu sumber input** bagi CTI (CTI juga memakai data tertutup/internal seperti telemetri EDR & insiden internal).
- **Threat Hunting:** Aktivitas **proaktif mencari ancaman tersembunyi** di dalam jaringan internal yang lolos dari deteksi otomatis, biasanya dipandu oleh hipotesis dari CTI (*intelligence-driven hunting*).
- **Incident Response (IR):** Aktivitas **reaktif menangani insiden aktif** (identifikasi, *containment*, *eradication*, *recovery*, *lessons learned*). IR memakai CTI untuk mempercepat *triage* dan *scoping*, lalu hasil temuan IR menjadi *internal intelligence* baru bagi tim CTI.

---

## 6. Bagaimana CTI Mendukung Tim Lain & Konsumen Organisasi (Lesson 6, 7 & 13)
**Intelligence Stakeholder Map (Deliverable Module 01):**
Setiap konsumen butuh produk yang berbeda:
- **SOC (Tier 1/2):** Butuh *alert enrichment*, konteks IOC/TTP agar *triage* cepat dan mengurangi *alert fatigue*.
- **Blue Team / Detection Engineering / Vulnerability Management:** Butuh TTP untuk bikin *detection rules* (Sigma/YARA) dan informasi eksploitasi aktif (KEV) untuk **prioritas patching** (bukan cuma lihat skor CVSS!).
- **Incident Response (DFIR):** Butuh profil aktor & *known TTPs* supaya tahu ke mana lagi harus mengecek jejak penyerang di jaringan (*scoping*).
- **Red Team / Purple Team:** Butuh TTP aktor nyata yang menargetkan industri mereka untuk melakukan **Adversary Emulation** (menguji apakah pertahanan Blue Team benar-benar tahan terhadap ancaman relevan).
- **GRC (Governance, Risk & Compliance):** Butuh pemetaan ancaman nyata terhadap *risk register*, kepatuhan regulasi (mis. DORA, NIS2, ISO 27001, PDP), dan *third-party/vendor risk*.
- **Executive Leadership (CISO / Board):** Butuh terjemahan ancaman teknis ke **risiko bisnis** (kerugian finansial, reputasi, gangguan operasional) untuk keputusan anggaran & strategi.

---

## 7. Aktor, Kampanye, IOC, IOA, dan TTP (Lesson 8 & 9)

### Kategori Threat Actors & Motivasi
- **Nation-State / APT (Advanced Persistent Threat):** Didukung negara; motivasi spionase, geopolitik, sabotase infrastruktur kritis; sumber daya besar & sabar (*stealthy*).
- **Cybercriminals (eCrime / Ransomware):** Motivasi **finansial** (pemerasan, pencurian data/kartu kredit, RaaS).
- **Hacktivists:** Motivasi **ideologi, politik, atau sosial** (DDoS, *web defacement*, *doxing* / *data leak* untuk publisitas).
- **Insider Threats:** Orang dalam (karyawan/kontraktor)—bisa *malicious* (sakit hati/disuap) atau *negligent* (lalai).

### Definisi Konsep Penting
- **IOC (Indicator of Compromise):** Bukti forensik/artefak **statis** bahwa kompromi *telah* terjadi (bersifat reaktif/historis). Contoh: File hash MD5/SHA256, IP address C2, nama domain jahat.
- **IOA (Indicator of Attack):** Jejak perilaku **dinamis/real-time** yang menunjukkan serangan *sedang berlangsung*, fokus pada **niat/aksi penyerang** tanpa peduli tools/hash apa yang dipakai. Contoh: `winword.exe` men-*spawn* `powershell.exe` dengan perintah *encoded*, lalu membuat *scheduled task* dan koneksi keluar ke port tak wajar.
- **TTP (Tactics, Techniques, and Procedures):**
  - **Tactic:** *Why* (tujuan tahapan penyerang, misal *Credential Access*, *Persistence*).
  - **Technique:** *How* (metode mencapai tujuan, misal *OS Credential Dumping: LSASS Memory*).
  - **Procedure:** Implementasi spesifik/detail alat & perintah yang dipakai grup tertentu (misal menjalankan `rundll32.exe comsvcs.dll, MiniDump` dengan pola argumen khas grup tersebut).
- **Intrusion:** Satu kejadian pembobolan spesifik pada suatu target.
- **Campaign:** Serangkaian *intrusions* terkoordinasi dalam periode waktu tertentu dengan tujuan, target, atau infrastruktur/TTP yang saling terkait.
- **Adversary / Threat Actor:** Individu atau kelompok di balik berbagai *campaigns* dan *intrusions*.

---

## 8. Membaca Laporan Publik & Keterbatasan IOC Feeds (Lesson 10 & 11)
**Mengapa IOC Feeds saja TIDAK CUKUP (*Context > Volume*):**
1. **Umur Pendek (*Short Lifespan / Ephemeral*):** Penyerang bisa mengganti hash malware dalam hitungan detik dan mengganti IP/domain C2 dalam hitungan menit/jam (pakai Cloud/CDN).
2. **False Positives Tinggi:** IP di IOC feed bisa saja IP *shared hosting*, CDN (Cloudflare), atau infrastruktur cloud sah yang kebetulan pernah dipakai penyerang, sehingga memblokir buta bisa mematikan layanan bisnis!
3. **Lack of Context:** Punya 1 juta IP jahat tanpa tahu *siapa aktornya, malware apa, kapan aktifnya, dan apakah relevan dengan kita* hanya memicu **Alert Fatigue** di SOC.
4. **Hanya Menangkap Ancaman Lama:** IOC feed hanya mendeteksi apa yang *sudah diketahui* di masa lalu, gagal mendeteksi infrastruktur baru.

**Cara Membaca Laporan CTI Publik dengan Kritis:**
- Pisahkan antara **fakta observasi langsung** (telemetri insiden asli) dengan **asumsi/atribusi penulis**.
- Perhatikan **tanggal publikasi** (apakah IOC-nya sudah basi, tapi TTP-nya masih relevan?).
- Ambil **TTPs & perilaku deteksi (IOA)** sebagai nilai utama jangka panjang, bukan sekadar *copy-paste* daftar IOC di bagian akhir laporan.

---

## 9. Ethics, Legality & Responsibility in Intelligence Work (Lesson 12)
Seorang analis CTIGA wajib beroperasi dalam koridor hukum, regulasi, dan etika:
1. **Dilarang "Hack Back" atau Akses Tanpa Izin:** Analis CTI tidak boleh membobol server C2 penyerang, meretas balik, atau mengakses sistem privat tanpa otorisasi hukum (melanggar UU ITE / CFAA / hukum pidana siber).
2. **Privasi & Perlindungan Data (GDPR / UU PDP):** Hati-hati saat mengumpulkan data dari *data breach* / *paste sites* / *stealer logs* yang mengandung PII (*Personally Identifiable Information*). Simpan hanya yang diperlukan secara sah untuk pertahanan, minimalkan eksposur data pribadi.
3. **Kepatuhan Terms of Service & Hukum Pengumpulan:** Pahami batas hukum *scraping*, penyamaran (*sock puppets*) di forum tertutup, dan jangan pernah membayar/mendanai aktivitas kriminal tanpa kajian hukum & persetujuan resmi (*legal counsel*).
4. **Information Sharing & TLP (Traffic Light Protocol - FIRST Standard):** Wajib menghormati label distribusi saat berbagi intelijen:
   - **TLP:RED** — Hanya untuk penerima spesifik yang hadir/disebut langsung (*personal/eyes only*). Dilarang dibagikan ke siapa pun di luar itu, termasuk tim lain di organisasi yang sama tanpa izin.
   - **TLP:AMBER+STRICT** — Hanya boleh dibagikan di dalam **organisasi penerima sendiri** (*need-to-know*).
   - **TLP:AMBER** — Boleh dibagikan terbatas ke dalam organisasi penerima **dan klien/mitra langsung** yang terdampak (*need-to-know* untuk mitigasi).
   - **TLP:GREEN** — Boleh dibagikan ke komunitas keamanan/sektor mitra, tapi **tidak boleh dipublikasikan secara terbuka di internet publik**.
   - **TLP:CLEAR** (dulu TLP:WHITE) — Bebas dibagikan ke publik tanpa batasan (sesuai hak cipta standar).
5. **Tanggung Jawab Analitis (Objectivity & Integrity):** Jangan memalsukan atau memaksakan atribusi ke negara/grup tertentu demi sensasi atau tekanan manajemen tanpa bukti yang memadai.
