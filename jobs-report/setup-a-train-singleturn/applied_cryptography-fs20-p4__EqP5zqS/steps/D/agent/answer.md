**Question D – Dangers of EXPORT Cipher Suites**  

TLS versions prior to 1.3 still allowed the use of *export‑grade* cipher suites such as  

```
TLS_RSA_EXPORT_WITH_RC4_40_MD5
```  

These suites were introduced to satisfy historic U.S. export‑control rules that limited the strength of cryptographic material that could be shipped abroad. Their presence in a modern TLS implementation creates several serious security hazards.

---

### 1. Weak key material – easy exhaustive‑search attacks  

| Component | Export limitation | Practical impact |
|-----------|-------------------|-------------------|
| **Symmetric encryption** | ≤ 40‑bit key (RC4‑40, 3DES‑40, AES‑40) | A 40‑bit key space ≈ 2³⁰ ≈ 1 billion possibilities. Modern GPUs / ASICs can exhaust this space in seconds to minutes, yielding full plaintext recovery. |
| **RSA key exchange** | ≤ 512‑bit modulus (RSA_EXPORT) | 512‑bit RSA can be factored in a few hours on a modest cluster (Coppersmith’s method, GNFS). Once the private exponent is recovered, the premaster secret is exposed. |
| **Diffie–Hellman (DH) export** | ≤ 512‑bit prime (DH_EXPORT) | 512‑bit DH parameters are also factorable with similar effort, enabling the classic “Logjam” attack. |

Because confidentiality in TLS rests on the secrecy of the premaster secret (or the DH shared secret), breaking the weak key material instantly compromises the entire session.

---

### 2. Downgrade (forcing) attacks – the *export* suites become a backdoor  

Even if a client and server both support strong suites, a man‑in‑the‑middle (MITM) can manipulate the **ClientHello** / **ServerHello** messages:

1. **ClientHello** → attacker strips all strong suites, leaving only export suites.
2. **ServerHello** → server picks an export suite (it believes the client offered only those).
3. The attacker now knows that the session will use weak keys and can **pre‑compute** the factorisation of the 512‑bit RSA modulus or the DH group in advance.

This is the essence of the *FREAK* (Factoring RSA Export Keys) and *Logjam* attacks. The attacker does **not** need to break the strong suite; they simply force the use of the weak one and then break it with negligible effort.

---

### 3. Legacy algorithms with known cryptanalytic weaknesses  

Export suites usually couple a weak key size with older primitives:

* **RC4** – exhibits biased keystream bytes; with enough ciphertext an attacker can recover plaintext even without breaking the key (the “RC4 biases” attack).
* **MD5** – vulnerable to collision attacks; if used for the MAC (HMAC‑MD5) it allows forgery of integrity tags under certain conditions.

Thus, even if the 40‑bit key were somehow protected, the surrounding algorithms provide additional avenues for attack.

---

### 4. Expanded attack surface – implementation complexity  

Supporting export suites forces TLS implementations to keep:

* Additional code paths for small‑key cryptography.
* Separate code for RSA_EXPORT, DH_EXPORT, and RC4‑40.  

Each extra code path is a potential source of bugs (e.g., side‑channel leakage, incorrect padding checks). The *Heartbleed*‑type memory‑safety bugs are more likely when the code base is larger.

---

### 5. Real‑world consequences  

* **FREAK (2015)** – attackers exploited servers that still advertised RSA_EXPORT; forcing a 512‑bit RSA key, factoring it, and decrypting HTTPS traffic.
* **Logjam (2015)** – similar downgrade on DH_EXPORT suites (40‑bit or 512‑bit DH groups), enabling the attacker to compute the shared secret.
* **RC4 attacks** – “RC4 bias” attacks demonstrated plaintext recovery within a few hundred megabytes of TLS traffic.

All of these attacks were possible **because** the export suites were still present in the protocol, even when never selected by honest parties.

---

### 6. Summary of dangers  

1. **Trivially breakable key sizes** (40‑bit symmetric, 512‑bit RSA/DH) → immediate loss of confidentiality.  
2. **Downgrade feasibility** → an active MITM can force a session into a weak suite and then break it offline.  
3. **Weak cryptographic primitives** (RC4, MD5) add further weaknesses beyond key length.  
4. **Increased implementation complexity** → higher probability of subtle bugs and side‑channel leaks.  
5. **Historical attacks (FREAK, Logjam)** prove that keeping export suites enabled is a practical vulnerability, not just a theoretical concern.

Because of these reasons, modern TLS (1.2 with “strong‑cipher‑only” configurations and all TLS 1.3 deployments) **deprecates and removes** all EXPORT cipher suites. Their continued presence undermines the fundamental security goals of TLS: *confidentiality, integrity, and authenticity* of the communication channel.
