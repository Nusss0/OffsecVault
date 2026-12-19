---
tags:
  - portswigger
  - authentication
  - web-security
---
> Source : [PortSwigger Web Security Academy - Authentication](https://portswigger.net/web-security/authentication)

# Authentication - Overview & Mindset

## Core Concept

> **Authentication** is the process of verifying the identity of a user or client before granting access to protected resources or functionality.

Authentication relies on one or more of three factor categories:
* **Knowledge Factors (Something You Know):** Passwords, PINs, or security question answers.
* **Possession Factors (Something You Have):** Physical tokens, hardware security keys, or mobile devices (OTP/push).
* **Inherence Factors (Something You Are or Do):** Biometrics (fingerprint, face) or behavioral patterns.

---

## Authentication vs. Authorization

Understanding the boundary between identity verification and permission enforcement prevents conflating broken authentication with access control flaws:

| Aspect | Authentication (AuthN) | Authorization (AuthZ) |
| :--- | :--- | :--- |
| **Core Question** | *Who are you?* | *What are you allowed to do?* |
| **Mechanism** | Login forms, MFA, session tokens, API keys | Role checks, ACLs, ownership validation |
| **Failure Mode** | Attacker logs in as another user (account takeover) | Authenticated user accesses unauthorized data/actions (IDOR, PrivEsc) |

---

## How Authentication Vulnerabilities Arise

Most broken authentication issues stem from two root causes:

1. **Weak Brute-Force Protection:** Missing or bypassable rate limiting, IP-based lockouts spoofable via headers (`X-Forwarded-For`), or verbose responses enabling username enumeration.

2. **Implementation & Logic Flaws:** Broken session handling, predictable reset tokens, skippable multi-step workflows (e.g., jumping past the 2FA step), or client-side trust in cookies/parameters.

> [!warning] Impact & Attack Surface Expansion
> Compromising even a low-privileged account often exposes internal endpoints (file uploads, search filters, profile updates) that are unreachable from unauthenticated pages, enabling further high-severity exploits.

---

## Black-Box Assessment Mindset

```mermaid
flowchart TD
    A["Identify Auth Entry Points"] --> B["Username Enumeration"]
    A --> C["Brute-Force / Rate-Limit Bypass"]
    A --> D["MFA & Multi-Step Logic"]
    A --> E["Password Reset & Stay-Logged-In"]
    B --> B1["Response diffs, status codes, timing"]
    C --> C1["Header spoofing, JSON arrays, lockout reset"]
    D --> D1["Step skipping, response manipulation, code brute-force"]
    E --> E1["Host header poisoning, token predictability, weak cookies"]
```

### Target Areas in This Module

1. **Password-Based Login:** Username enumeration, response/timing discrepancies, and brute-force protection bypasses.
2. **Multi-Factor Authentication (MFA):** Step-skipping logic flaws, OTP brute-forcing, and flawed session state before 2FA completion.
3. **Other Auth Mechanisms:** Password reset flaws, "stay logged in" cookie weaknesses, and account locking logic bugs.

> [!tip] PortSwigger Wordlists
> PortSwigger provides dedicated candidate lists for authentication labs: [Candidate Usernames](https://portswigger.net/web-security/authentication/auth-lab-usernames) and [Candidate Passwords](https://portswigger.net/web-security/authentication/auth-lab-passwords).

---

## Lab Progress Tracker (PortSwigger)

| Lab | Level | Mechanism / Technique | Status |
| :--- | :--- | :--- | :--- |
| Username enumeration via different responses | Apprentice | Status code / error message diff | `[ ] Pending` |
| Username enumeration via subtly different responses | Practitioner | Subtle body diff (grep/extract) | `[ ] Pending` |
| Username enumeration via response timing | Practitioner | Timing side-channel + long password + `X-Forwarded-For` | `[ ] Pending` |
| Broken brute-force protection, IP block | Practitioner | Counter reset via periodic valid login | `[ ] Pending` |
| Username enumeration via account lock | Practitioner | Account lockout message diff | `[ ] Pending` |
| Broken brute-force protection, multiple credentials per request | Expert | JSON password array in single request | `[ ] Pending` |

---

## Related Notes & References

* [[_PortSwigger]] — Master 9-topic PortSwigger roadmap.
* **Module Sub-Notes:**
  * [[01 - Password-Based Login]] ([PortSwigger Source](https://portswigger.net/web-security/authentication/password-based))
  * `02 - Multi-Factor Authentication (MFA)` ([PortSwigger Source](https://portswigger.net/web-security/authentication/multi-factor))
  * `03 - Other Auth Mechanisms` ([PortSwigger Source](https://portswigger.net/web-security/authentication/other-mechanisms))
  * `99 - Authentication Cheat Sheet`
* **Preventive Guidance:** [How to secure your authentication mechanisms](https://portswigger.net/web-security/authentication/securing)
* **Deferred (Outside Core 9):** [OAuth Authentication](https://portswigger.net/web-security/oauth)
