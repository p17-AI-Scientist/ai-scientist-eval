# Problem 4 – Question D  

## 1.  What an “EXPORT” cipher suite is  

In the 1990s the United States imposed export restrictions on cryptographic software.  
TLS therefore defined *export‑grade* suites that deliberately **limited the size of the secret material**:

| Example suite | Export‑grade restriction |
|---------------|--------------------------|
| `TLS_RSA_EXPORT_WITH_RC4_40_MD5` | – Symmetric encryption key = **40 bits** (RC4‑40)  <br>– RSA public key ≤ **512 bits** (export‑grade RSA) <br>– MAC = MD5 (weak hash) |
| `TLS_DH_EXPORT_WITH_DES40_CBC_SHA` | – 40‑bit DES key, 512‑bit DH modulus, SHA‑1 MAC, etc. |
| `TLS_DHE_RSA_EXPORT_WITH_DES40_CBC_SHA` | – DH (or RSA) key ≤ 512 bits, 40‑bit DES key, … |

The intention was that these suites could be used only in “export” versions of browsers, while domestic versions would negotiate stronger suites.  

---

## 2.  Security dangers introduced by export suites  

### 2.1  **Insufficient key entropy → feasible exhaustive search**  

*Symmetric key*  
- 40‑bit keys have a key‑space of \(2^{40}\) ≈ \(10^{12}\) possibilities.  
- Modern hardware (GPUs, FPGAs, ASICs) can test > 10⁹ keys/s; the entire space can be searched in **minutes to hours**.  
- Consequently an adversary who records a TLS session can recover the session key and decrypt all application data.

*Asymmetric key*  
- 512‑bit RSA modulus can be factored with the **Number Field Sieve** in a few hours on a modest cluster (the 1999 **RSA‑512** challenge was broken in < 2 weeks; today it takes < 1 day).  
- Once the private RSA key is recovered, any pre‑master secret that was encrypted with the export RSA public key can be decrypted, yielding the master secret directly.

*Diffie–Hellman* (if the suite uses DH/ DHE)  
- Export‑grade DH groups have ≤ 512‑bit modulus; the discrete‑log problem in such groups is also solvable in a few hours with modern algorithms.  

**Result:** *Full break of confidentiality* for any session that negotiates an export suite.

### 2.2  **Weak MAC / hash function ⇒ integrity attacks**  

- Many export suites use **MD5** as the MAC hash. MD5 possesses well‑known collision attacks (practical since 2004).  
- In the TLS MAC construction (HMAC‑MD5), a collision does **not** directly give a forgery, but the reduced security level (128‑bit internal state) makes pre‑image attacks easier and also facilitates length‑extension attacks when the MAC is not properly keyed.  
- Even if the MAC is still HMAC‑based, the *effective* security is limited to ≈ 80 bits due to the 40‑bit encryption key, making a **combined confidentiality+integrity** attack feasible.

### 2.3  **RC4 biases and related‑key attacks**  

- RC4 (even with a full 128‑bit key) suffers from well‑documented keystream biases that enable *plaintext‑recovery* attacks (e.g., the *Bar Mitzvah* attack).  
- When the key size is reduced to 40 bits, the biases become *far more exploitable* because the attacker can recover the key by observing a relatively small number of ciphertexts and applying known bias‑exploitation techniques.  

### 2.4  **Downgrade (fallback) attacks**  

- Export suites provide a **low security “fallback”** that an active network attacker can force the parties to use.  
- The attacker can **strip or modify** the `ClientHello` so that the server believes the client only offered export suites (or can inject a bogus `ServerHello` offering an export suite).  
- Because the client typically accepts any suite that appears in the ServerHello (unless the client implements *fallback‑SCSV*), the session is downgraded to a weak suite, after which the attacker can mount the exhaustive‑search attacks described above.  
- This class of attack is the basis of the historical **“FREAK”** (Factoring RSA Export Keys) and **“Logjam”** (Export‑grade Diffie–Hellman) vulnerabilities.

### 2.5  **Loss of forward secrecy**  

- Export‑grade RSA key exchange does **not** provide forward secrecy; the master secret is directly encrypted with the weak RSA public key.  
- When the server’s export RSA key is factored (or the DH parameters are broken), *all past sessions* that used that key become decryptable, violating the forward‑secrecy property that modern TLS aims to preserve.

### 2.6  **Protocol‑level compatibility issues leading to silent failures**  

- Many implementations (especially older ones) treat export suites as “legal” and will silently fall back to them when they cannot agree on a stronger suite.  
- This silent fallback can go unnoticed by the user, giving the illusion of a secure connection while the underlying cryptography is trivially broken.

---

## 3.  Formal reasoning why the dangers are critical  

Let  

- \(K_s\) be the symmetric key (size 40 bits).  
- \(N\) be the number of observed ciphertext blocks for a given session.  

A brute‑force attacker can perform:

\[
\text{Cost}_{\text{sym}} = 2^{40} \times C_{\text{enc}}
\]

where \(C_{\text{enc}}\) is the cost of a single RC4 encryption (a few CPU cycles).  With modern GPUs, \(C_{\text{enc}}\) is on the order of \(10^{-9}\) s, giving a total time < hour.

For RSA‑export (512‑bit modulus \(n\)), the Number Field Sieve runs in time:

\[
\text{Cost}_{\text{RSA}} = L_n\left[1/3, (64/9)^{1/3}\right] \approx 2^{40}\text{–}2^{50}
\]

which is comparable to the symmetric brute‑force effort and within reach of a modest cluster.

Hence the *combined* attack complexity is on the order of \(2^{40}\)‑\(2^{50}\) operations, which is **far below the 128‑bit security level** that TLS aims for.  An attacker who can capture a single TLS session (e.g., via passive network monitoring) can recover the plaintext with realistic resources.

---

## 4.  Consequences and modern mitigation  

- **Export suites have been removed** from the TLS specifications after version 1.2 (RFC 8446 – TLS 1.3 – explicitly forbids them).  
- Modern browsers and servers **disable** these suites by default and reject handshakes that propose them.  
- The *fallback‑SCSV* signal (RFC 7507) was introduced precisely to detect and abort unintended downgrades to export‑grade suites.  

Nevertheless, legacy systems that still support export suites remain vulnerable to the attacks described above and must be upgraded or configured to disallow them.

---

## 5.  Summary  

Export cipher suites such as `TLS_RSA_EXPORT_WITH_RC4_40_MD5` are dangerous because they:

1. **Enforce weak key sizes** (40‑bit symmetric keys, ≤ 512‑bit RSA/DH), making exhaustive search or factorisation feasible.  
2. **Employ weak MAC/hashing** (MD5) and biased stream ciphers (RC4‑40), facilitating integrity and plaintext‑recovery attacks.  
3. **Enable downgrade attacks** (FREAK, Logjam) that force a connection onto the weak suite, compromising confidentiality and integrity.  
4. **Break forward secrecy**—once the export RSA or DH parameters are broken, all past sessions can be decrypted.  

These weaknesses reduce the effective security from the intended 128‑bit (or higher) level to at most ~40 bits, a level that can be broken with modest contemporary computing resources.  Consequently, export suites are considered **insecure** and have been eliminated from all modern TLS deployments.
