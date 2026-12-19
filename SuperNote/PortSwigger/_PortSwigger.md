---
tags:
  - portswigger
  - web-security
  - roadmap
---
> Source : [PortSwigger Web Security Academy](https://portswigger.net/web-security)

# PortSwigger Web Security Academy - Roadmap

Focused 9-topic learning path covering the essential web exploitation fundamentals for CTF competitions and **BSCP (Burp Suite Certified Practitioner)** preparation.

---

## Core Topics Tracker

- [ ] **1. SQL Injection** — Direct & blind query manipulation, UNION enumeration, error/time-based extraction, and OAST. *(16 solved; 2 OAST labs pending Burp Pro Trial)*
  - [[00 - SQLi Overview & Mindset]]
  - [[01 - UNION Attacks & DB Enumeration]]
  - [[02 - Blind SQLi Techniques]]
  - [[99 - SQLi Cheat Sheet]]
- [ ] **2. Authentication** — Password-based login flaws, MFA bypasses, session/reset logic flaws, and brute-force protection bypasses. *(In Progress)*
  - [[00 - Authentication Overview & Mindset]]
  - [[01 - Password-Based Login]]
- [ ] **3. Access Control & IDOR** — Horizontal/vertical privilege escalation and broken object-level authorization.
- [ ] **4. Cross-Site Scripting (XSS)** — Reflected, stored, and DOM-based XSS, context escaping, and CSP bypasses.
- [ ] **5. Cross-Site Request Forgery (CSRF)** — Token validation bypasses, SameSite cookie behavior, and state-changing exploits.
- [ ] **6. File Upload Vulnerabilities** — Content-Type/extension bypasses, path traversal in filenames, and web shell execution.
- [ ] **7. Server-Side Request Forgery (SSRF)** — Internal service probing, cloud metadata access, and filter/blacklist bypasses.
- [ ] **8. OS Command Injection** — Direct and blind command execution via shell metacharacters and out-of-band channels.
- [ ] **9. Information Disclosure** — Error message leaks, debug endpoints, backup files, and version control exposure.

---

## Deferred Topics (Outside Core 9)

* **OAuth Authentication:** Deferred until core 9 topics are complete ([PortSwigger OAuth](https://portswigger.net/web-security/oauth)).
* **Burp Pro / Collaborator Labs:** Tracked per module as `[ ] Pending (Burp Pro Trial)` to be cleared together during the 30-day Burp Pro trial.
