# Module 02 - Intelligence Requirements, Sources & OSINT Collection

> Catatan ini mencakup seluruh **Lesson 1 s.d. Lesson 15** pada Module 02 CTIGA dengan istilah bahasa Inggris asli sesuai standar ujian.

---

## 1. Intelligence Objectives, PIRs, dan EEIs (Lesson 1, 2, 3, 4 & 15)

Ini adalah fondasi **Governance di CTI** dan hampir pasti keluar di ujian CTIGA! Tanpa Requirements, tim CTI hanya akan "mengumpulkan segalanya tapi tidak menjawab apa-apa".

### Hierarki Kebutuhan Intelijen (Dari Bisnis ke Teknis)
1. **Business Needs / Crown Jewels (Kebutuhan Bisnis):**
   - Apa aset terpenting organisasi (*crown jewels*), proses bisnis kritis, regulasi yang mengikat, dan *risk appetite* manajemen?
   - *Contoh Bisnis:* "Perusahaan kita (Fintech) akan meluncurkan sistem pembayaran QR lintas negara di Asia Tenggara kuartal depan."
2. **Intelligence Objectives (Tujuan Intelijen):**
   - Sasaran umum program CTI untuk melindungi tujuan bisnis tersebut.
   - *Contoh:* "Mengidentifikasi ancaman siber terhadap infrastruktur pembayaran API dan dompet digital di Asia Tenggara."
3. **PIR — Priority Intelligence Requirements (Lesson 2):**
   - Pertanyaan tingkat tinggi (*high-level strategic/operational questions*) yang disepakati bersama pimpinan/stakeholder, yang jawabannya **krusial bagi pengambilan keputusan bisnis & pertahanan**.
   - **Ciri PIR yang baik:** Spesifik pada satu topik, tidak bias, terikat waktu/konteks organisasi, berfokus pada ancaman/risiko (bukan solusi teknis sempit), dan bisa dijawab.
   - *Contoh PIR:* "Kelompok ransomware atau aktor finansial mana yang aktif menargetkan penyedia pembayaran di Asia Tenggara dalam 6 bulan terakhir, dan metode akses awal (*initial access*) apa yang mereka gunakan?"
4. **SIR / EEI — Specific Intelligence Requirements / Essential Elements of Information (Lesson 3):**
   - Pertanyaan teknis/spesifik dan fakta granular yang **harus dikumpulkan analis di lapangan** untuk menjawab satu PIR (*building blocks* dari PIR).
   - *Contoh EEI untuk menjawab PIR di atas:*
     - CVE apa saja pada API gateway / VPN (misal Fortinet, Ivanti, Nginx) yang sedang dieksploitasi aktif di sektor fintech?
     - Domain *phishing* apa yang baru didaftarkan dengan kata kunci merek perusahaan kita minggu ini?
     - Apakah ada kredensial karyawan/API key perusahaan kita yang bocor di *stealer logs* atau *paste sites*?

> **Rumus Cepat Ingat:**
> `Business Risk` → melahirkan `PIR` (*Pertanyaan Strategis/Operasional untuk Bos/Defender*) → dipecah menjadi `EEI` (*Daftar Fakta/Data Spesifik yang Dicari Analis di Sumber/Tools*).

---

## 2. Creating Investigative Hypotheses for CTI (Lesson 5)
Sebelum mulai *collection* atau *hunting*, analis membuat **Investigative Hypothesis** (pernyataan sementara yang bisa diuji benar/salahnya menggunakan bukti, bukan tebakan buta).
- **Struktur Hipotesis yang Baik:** *Actor/Threat + Target/Asset + Mechanism/TTP + Observable Evidence*.
- **Contoh:** *"Jika kelompok eCrime X menargetkan peluncuran aplikasi baru kita (Target), maka mereka kemungkinan besar akan mendaftarkan domain mirip nama brand kita (typosquatting) dengan sertifikat TLS gratis untuk credential harvesting dalam 30 hari sebelum rilis."*
- Dari hipotesis ini, analis langsung tahu **apa yang harus dikumpulkan** (misal memonitor *Certificate Transparency logs* dan passive DNS).

---

## 3. Sumber Terbuka (OSINT) untuk Threat Intelligence (Lesson 6, 7 & 8)

OSINT bukan sekadar *googling*, melainkan pengumpulan terstruktur dari sumber publik legal:

### A. Sumber Terpercaya & Terstruktur (Lesson 7)
- **CERTs / CSIRTs & Badan Pemerintah (CISA, BSSN, ENISA, JPCERT, US-CERT):**
  - Sangat kredibel (*high reliability*). Contoh vital: **CISA KEV (*Known Exploited Vulnerabilities*)** untuk daftar kerentanan yang terbukti dieksploitasi di dunia nyata, dan *CISA Cybersecurity Advisories*.
- **Vendor Threat Reports & Technical Blogs (Mandiant, CrowdStrike, Microsoft Threat Intelligence, Kaspersky Securelist, Cisco Talos, Unit 42):**
  - Kaya akan analisis mendalam tentang APT, malware, dan pemetaan MITRE ATT&CK. *Catatan kritis:* Tetap waspadai *visibility bias* (vendor hanya melihat data dari pelanggan mereka sendiri) dan unsur pemasaran produk.
- **Public Databases:** CVE/NVD, MITRE ATT&CK knowledge base, MalwareBazaar, ThreatFox, URLhaus (abuse.ch), Ransomware.live.

### B. Sumber Komunitas, Sosial & Semi-Terstruktur (Lesson 8)
- **GitHub / GitLab:** Mencari *Proof-of-Concept (PoC)* eksploit baru, repositori alat penyerang, atau kebocoran tak sengaja (*leaked API keys, hardcoded secrets, config files*).
- **Paste Sites (Pastebin, Ghostbin, dll.):** Sering dipakai untuk membuang daftar akun bocor (*combo lists*), *doxing*, atau *script* tahap kedua malware.
- **Forums, Social Media (X/Twitter, Reddit) & Public Channels (Telegram, Discord):**
  - Peneliti keamanan sering membagikan IOC *zero-day* lebih cepat di X/Mastodon dibanding laporan resmi.
  - Grup *hacktivist* dan *ransomware* sering mengumumkan klaim korban atau koordinasi serangan DDoS di channel Telegram publik. *(Waspada: klaim mereka sering dilebih-lebihkan / disinformasi!)*

---

## 4. Riset Infrastruktur & IOC Enrichment Tools (Lesson 9 & 10)

Di ujian CTIGA, kamu wajib paham **kapan memakai tool yang mana** (fungsi spesifiknya):

### A. Researching Malicious Infrastructure (Lesson 9)
| Tool | Fungsi Utama bagi Analis CTI |
| :--- | :--- |
| **WHOIS** | Mengecek data registrasi domain/IP: registrar, tanggal pembuatan domain (*newly registered domain* = indikasi kuat *phishing*/C2), nameserver, dan histori kepemilikan (jika tidak terproteksi *privacy guard*). |
| **Shodan & Censys** | Mesin pencari perangkat/server yang terekspos ke internet (*internet-wide scanning*): melihat port terbuka, *service banner*, versi software, dan **sertifikat SSL/TLS** untuk menemukan server C2 (misal Cobalt Strike, AsyncRAT) atau mengecek eksposur aset sendiri. |
| **SecurityTrails (Passive DNS)** | Melihat histori resolusi DNS (IP mana saja yang pernah menunjuk ke suatu domain, atau domain apa saja yang pernah numpang di 1 IP yang sama) serta *subdomains*. Sangat ampuh untuk **infrastructure pivoting**! |

### B. IOC Enrichment (Lesson 10)
*Enrichment* = memperkaya indikator mentah (IP/domain/hash/URL) dengan konteks reputasi, perilaku, dan relasi:
| Tool | Fungsi Utama bagi Analis CTI |
| :--- | :--- |
| **VirusTotal (VT)** | Memeriksa reputasi file hash, URL, domain, dan IP dari puluhan mesin antivirus + melihat relasi grafik (*communicating files, downloaded files, passive DNS*). |
| **URLScan.io** | Mengunjungi & memotret (*sandbox rendering*) halaman web mencurigakan secara aman untuk melihat DOM, *redirects*, tangkapan layar (*phishing kit*), dan request jaringan tanpa harus membukanya di browser sendiri. |
| **AbuseIPDB** | Mengecek reputasi IP berdasarkan laporan komunitas mengenai aktivitas *scanning*, *brute-force*, spam, atau eksploitasi web, lengkap dengan info ISP/ASN dan lokasi negara. |
| **AlienVault OTX (Open Threat Exchange)** | Platform berbagi CTI komunitas berbasis **"Pulses"** (kumpulan IOC yang dikelompokkan berdasarkan suatu kampanye/ancaman/laporan beserta konteks dan TTP-nya). |

---

## 5. Safe Collection: Basic OPSEC for CTI Analysts (Lesson 11)
**OPSEC (Operational Security)** melindungi identitas analis dan organisasi agar penyerang **tidak sadar sedang diselidiki (*tipping off the adversary*)** dan agar analis tidak terkena malware:

1. **JANGAN PERNAH menyentuh infrastruktur penyerang langsung dari IP kantor/rumah!**
   - Jika penyerang melihat IP publik perusahaanmu mengakses halaman login C2 atau *phishing* mereka di log servernya, mereka tahu sedang diselidiki dan bisa langsung mengganti infrastruktur atau mempercepat serangan (*ransomware detonation*).
2. **Gunakan Non-Attributable Infrastructure:** Gunakan VPN khusus riset, jaringan terisolasi (*dirty line*), mesin virtual sekali pakai (*disposable VM*), atau browser cloud terisolasi.
3. **Hati-hati Saat Upload File ke VirusTotal / URLScan Publik!**
   - **Jebakan Ujian Klasik:** Jangan pernah meng-*upload* dokumen internal sensitif (misal dokumen *spear-phishing* yang berisi nama CEO atau data rahasia perusahaan) ke VirusTotal/URLScan mode **Public**! Penyerang memantau VirusTotal untuk mengecek apakah malware mereka sudah ketahuan target, dan pelanggan VT Enterprise lain bisa mengunduh sampel yang diunggah publik!
4. **Pisahkan Identitas (*Persona / Sock Puppet Hygiene*):** Jangan pernah memakai email kantor, nomor HP pribadi, atau *password* yang sama saat membuat akun riset di forum/Telegram.
5. **Defang IOCs saat Berbagi di Dokumen/Chat:** Ubah `http://evil.com` menjadi `hxxp://evil[.]com` dan `1.2.3.4` menjadi `1.2.3[.]4` agar penerima laporan tidak sengaja mengklik link aktif!

---

## 6. Organizing Collection & Avoiding Data Overload (Lesson 12 & 13)

### Alat Pengelolaan Koleksi (Lesson 12)
- **Fase Awal / Tim Kecil:** *Spreadsheets* & *Structured Notebooks* (Obsidian, Jupyter, OneNote) — murah dan cepat untuk investigasi ad-hoc, tetapi **tidak *scalable*** untuk korelasi otomatis jutaan indikator atau *automated sharing*.
- **Platform Khusus (TIP - Threat Intelligence Platform):**
  - **MISP (*Malware Information Sharing Platform*):** Fokus kuat pada penyimpanan terstruktur, korelasi otomatis antar-**Events/Attributes (IOCs)**, dan berbagi intelijen antar-organisasi/komunitas.
  - **OpenCTI:** Platform berbasis *knowledge graph* (menggunakan skema **STIX 2.1**) yang sangat kuat untuk memodelkan **relasi tingkat tinggi** antara *Threat Actor ↔ Campaign ↔ Malware ↔ TTP ↔ Victim ↔ Vulnerability*.

### Menghindari Data Overload / Collection Without Analysis (Lesson 13)
- Gejala kegagalan program CTI pemula: **"Collect Everything Syndrome"** (berlangganan puluhan feed, menumpuk jutaan IOC di database, tapi tidak ada analis yang sempat menganalisisnya).
- **Solusi:**
  1. Kembali ke **PIR & EEI** — jika suatu sumber tidak membantu menjawab satupun PIR organisasi, matikan/abaikan!
  2. Terapkan *deduplication*, *aging/TTL* (kedaluwarsa otomatis untuk IOC lama), dan *scoring*.
  3. Ukur kualitas sumber secara berkala (berapa banyak yang menghasilkan deteksi valid vs *false positive*).

---

## 7. Evaluasi Sumber: Reliability, Relevance & Timeliness (Lesson 14)

Analis CTI tidak boleh menelan mentah-mentah informasi dari sumber luar. Gunakan **3 kriteria evaluasi** ditambah standar **Admiralty System (NATO Code)**:

### A. Tiga Kriteria Utama
1. **Source Reliability & Credibility:** Seberapa jujur/kompeten sumbernya, dan seberapa masuk akal informasinya?
2. **Relevance:** Apakah ancaman ini menargetkan industri, teknologi (*tech stack*), atau wilayah geografis organisasi kita?
3. **Timeliness:** Apakah informasi ini masih mutakhir untuk ditindaklanjuti sekarang?

### B. Admiralty Scale / NATO System (6x6 Rating — Wajib Hafal Pola!)
Memisahkan penilaian **Sumbernya (Huruf A–F)** dengan penilaian **Isi Informasinya (Angka 1–6)** supaya tidak bias (sumber terpercaya bisa saja sesekali salah, dan sumber tidak dikenal bisa saja memberi bocoran akurat!).

| Kode Sumber (Source Reliability) | Arti | Kode Informasi (Information Credibility) | Arti |
| :--- | :--- | :--- | :--- |
| **A** | Completely reliable (Terbukti selalu akurat) | **1** | Confirmed by other independent sources (Terkonfirmasi independen) |
| **B** | Usually reliable (Biasanya akurat) | **2** | Probably true (Kemungkinan besar benar, logis) |
| **C** | Fairly reliable (Cukup dapat diandalkan) | **3** | Possibly true (Mungkin benar, belum terkonfirmasi) |
| **D** | Not usually reliable (Jarang akurat/meragukan) | **4** | Doubtful (Meragukan / tidak konsisten) |
| **E** | Unreliable (Terbukti tidak dapat dipercaya/bohong) | **5** | Improbable (Sangat tidak masuk akal / bertentangan bukti) |
| **F** | Reliability cannot be judged (Sumber baru, belum bisa dinilai) | **6** | Truth cannot be judged (Kebenaran belum bisa dinilai) |

> **Contoh Penerapan di Ujian:**
> - Advisory resmi dari CISA yang dikonfirmasi telemetri EDR kita sendiri = **`A1`**.
> - Akun anonim baru dibuat hari ini di forum *dark web* mengklaim membobol perusahaan kita, dan kita belum mengecek log server = **`F6`** (Sumber baru belum pernah diuji = `F`, kebenaran klaim belum ada bukti = `6` — **bukan** `E5`!).
