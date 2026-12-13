# Question A – Authentication  

## 1.  Definition of weak authentication  

Weak authentication is a verification process that relies on factors that are **easy to obtain, guess, or replay** and that provide **low assurance** that the claimed identity is genuine.  
Typical characteristics are:

| Property | Explanation |
|----------|--------------|
| **Low entropy** – the secret (e.g., a password) has a small search space, making exhaustive search feasible. |
| **Static secret** – the same credential is used for every login, so a captured value can be reused (replay attack). |
| **Single factor** – usually only “something you know” (a password or PIN) is checked. |
| **No binding to the user’s environment** – the verifier does not confirm that the prover is physically present or using a trusted device. |

Because of these properties, an attacker who obtains or guesses the credential can impersonate the user with a high probability. In security‑engineering terms, the *authentication assurance level* (AAL) of a weak scheme is typically **AAL1** (or lower) in the NIST SP 800‑63 framework.

### Example of weak authentication  

A common example is the use of a **simple password** such as *“Passw0rd!”* for a web service:

* The password is a single static secret.
* Its entropy is low (≈ 30 bits) and vulnerable to dictionary or offline brute‑force attacks.
* No additional factor (e.g., a device or biometric) is required.
* If the password is intercepted (phishing, key‑logging, or database breach) the adversary can replay it indefinitely.

Hence this scheme offers only weak assurance that the party presenting the password is the legitimate user.

---

## 2.  Definition of strong authentication  

Strong authentication provides **high assurance** that the presented identity belongs to the genuine principal. It typically satisfies the following criteria:

| Property | Explanation |
|----------|--------------|
| **Multi‑factor** – combines at least two of the three factors: *something you know* (password/PIN), *something you have* (cryptographic token, smart card, OTP generator), and *something you are* (biometric). |
| **High entropy or cryptographic protection** – secrets have ≥ 128 bits of entropy or are derived from cryptographically strong keys. |
| **Dynamic/one‑time values** – each authentication attempt uses a fresh value (nonce, challenge‑response, time‑based OTP) that cannot be reused. |
| **Binding to a trusted environment** – the verifier checks that the prover is using an authorized device or channel (e.g., TLS client certificates, hardware security modules). |
| **Resistance to replay, man‑in‑the‑middle, and credential‑theft** – even if an attacker learns part of the transcript, they cannot successfully authenticate without possessing the second factor. |
| **Assurance level** – corresponds to **AAL2 or AAL3** in NIST SP 800‑63, indicating strong or very strong authentication. |

Strong authentication therefore reduces the probability of successful impersonation to a negligible value (e.g., < 2⁻⁶⁴) even when an attacker has substantial resources.

### Example of strong authentication  

A widely deployed strong scheme is **FIDO2/WebAuthn with a hardware security key** (e.g., YubiKey) combined with a PIN:

1. **Something you have** – the private key is stored in a tamper‑resistant hardware authenticator and never leaves the device.  
2. **Something you know** – a PIN (or biometric) unlocks the authenticator before it can sign the challenge.  
3. **Challenge‑response** – the server sends a freshly generated, cryptographically random challenge (nonce).  
4. The authenticator signs the challenge with its private key, producing a signature that can be verified with the registered public key.  
5. Because the private key is bound to the hardware and the PIN, an attacker who steals the public key or intercepts the signature cannot replay it; a new challenge is required for each login.

The combination of a hardware‑bound secret and a user‑secret, together with per‑session randomness, yields strong authentication with a very low impersonation probability.

---

## 3.  Comparative reasoning  

| Aspect | Weak authentication | Strong authentication |
|--------|---------------------|------------------------|
| **Factors** | Typically one (knowledge only) | Two or more (knowledge + possession, or knowledge + biometric, etc.) |
| **Secret entropy** | Low (≤ ~30 bits) | High (≥ ~128 bits or cryptographic key) |
| **Replay protection** | Usually absent; same credential reused | Per‑session nonce/OTP; replay impossible |
| **Resistance to theft** | Compromised secret fully grants access | Attacker needs *both* factors; hardware token may be non‑extractable |
| **Assurance level** | AAL1 (low) | AAL2/AAL3 (high) |
| **Typical deployment** | Simple web logins, legacy systems | Modern banking, corporate VPNs, cloud‑based services using FIDO/U2F, PKI‑based client certificates |

Consequently, **weak authentication** is suitable only for low‑risk assets where usability outweighs security, whereas **strong authentication** is mandatory when protecting confidential data, privileged accounts, or any resource whose compromise would cause significant harm.
