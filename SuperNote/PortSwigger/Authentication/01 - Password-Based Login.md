---
tags:
  - portswigger
  - authentication
  - password-based
  - web-security
---
> Source : [PortSwigger Web Security Academy - Password-Based Login](https://portswigger.net/web-security/authentication/password-based)

# Password-Based Login Vulnerabilities

## Core Concept

> Password-based login relies on a single **knowledge factor** (`username` + `secret password`). If an attacker can enumerate valid usernames and bypass brute-force protections, account takeover becomes a matter of time and automation.

### Recon & Predictable Credentials

* **Username Discovery:** Check public user profiles, HTTP responses/headers (leaked support or admin emails), and predictable corporate patterns (`firstname.lastname@company.com`, `admin`, `administrator`).

* **Human Password Patterns:** Strict complexity rules often push users toward predictable mutations rather than true randomness (e.g., `Mypassword1!` -> `Mypassword1?` or `Mypassword2!` on forced rotation).

---

## Username Enumeration

Username enumeration occurs when an application's behavior differs between an **invalid username** and a **valid username with an incorrect password**, allowing an attacker to filter a massive wordlist down to confirmed accounts.

| Signal | What to Observe | Why It Leaks |
| :--- | :--- | :--- |
| **HTTP Status Code** | Different code (e.g., `302` or `403` vs `200`) for one candidate | Backend branches early when user exists |
| **Error Message** | Subtle character/punctuation/whitespace difference in response body | Different code paths return slightly non-identical strings (e.g., `"Invalid username"` vs `"Invalid username "` or missing period) |
| **Response Timing** | Longer response latency on valid usernames | Password hashing (`bcrypt`/`Argon2`) only executes if the username lookup succeeds |
| **Account Lockout** | `"Account locked"` / `"Too many attempts"` message | Confirms the username exists after exceeding the failure threshold |

> [!tip] Amplifying Timing Differences
> When timing differences are too subtle to distinguish from network jitter, submit an **excessively long password** (e.g., 100+ characters). If the backend only hashes the password when the username exists, the extra hashing work creates a measurable delay.

---

## Flawed Brute-Force Protection & Bypasses

Websites typically rely on **Account Locking** or **IP-Based Rate Limiting**. Poorly designed logic introduces direct bypasses:

### 1. IP Block Counter Reset

* **Flaw:** The backend tracks failed attempts per IP, but **resets the counter on any successful login** from that IP.
* **Bypass:** Interleave your own valid credentials (`wiener:peter`) every few guesses in the Intruder/script payload list so the failure counter never reaches the lockout threshold.

### 2. IP Spoofing via HTTP Headers

* **Flaw:** Rate limiter trusts client-supplied proxy headers (`X-Forwarded-For`, `X-Real-IP`, `True-Client-IP`) instead of the actual TCP socket IP.
* **Bypass:** Rotate a spoofed IP value in `X-Forwarded-For: 127.0.0.<n>` on every request.

### 3. Account Lockout Bypass (Password Spraying)

* **Flaw:** Locking an account after $N$ failed attempts protects individual users from deep brute-forcing, but fails against **horizontal** attacks.
* **Bypass (Password Spraying):**
  1. Build a list of valid/candidate usernames.
  2. Pick a tiny shortlist of common passwords $\le N$ (fewer than the lockout threshold, e.g., 2–3 passwords).
  3. Test those passwords across **all** usernames without locking any single account.

* **Credential Stuffing:** Using breached `username:password` pairs tries each username only once, completely bypassing per-account lockouts while exploiting password reuse.

### 4. Multiple Credentials per Request

* **Flaw:** Rate limiting counts **HTTP requests** rather than **password attempts** inside a single request.
* **Bypass:** If the login endpoint accepts JSON, test whether the `password` field accepts an **array of passwords** (`"password": ["pass1", "pass2", ...]`) to evaluate dozens/hundreds of guesses in one HTTP request.

---

## HTTP Basic Authentication

Legacy authentication scheme where the browser caches credentials and automatically attaches a static header on every subsequent request:

```http
Authorization: Basic base64(username:password)
```

### Key Weaknesses

* **Cleartext-Equivalent Transmission:** Base64 is encoding, not encryption; without HTTPS + HSTS, credentials are trivially captured via MitM.

* **No Built-in Brute-Force Protection:** Static credential format and lack of native lockout/rate-limiting make endpoints easy to brute-force.

* **CSRF Exposure:** Because the browser automatically attaches the `Authorization` header on cross-origin requests to that domain, Basic Auth provides zero inherent protection against CSRF.

---

## Mitigation

1. **Uniform Responses & Timing:** Return identical HTTP status codes, byte-for-byte identical error messages, and run dummy password-hash operations when a username does not exist to prevent timing side-channels.
2. **Robust Rate Limiting:** Enforce limits on the true socket IP + account/device fingerprint, never trust spoofable headers (`X-Forwarded-For`) unless behind a strictly configured trusted proxy, and count individual authentication attempts rather than raw HTTP requests.
3. **Avoid HTTP Basic Auth:** Use modern session-based or token-based authentication over HTTPS with HSTS and anti-CSRF protections.

---

## Related Notes

* [[00 - Authentication Overview & Mindset]]
* [[_PortSwigger]]
