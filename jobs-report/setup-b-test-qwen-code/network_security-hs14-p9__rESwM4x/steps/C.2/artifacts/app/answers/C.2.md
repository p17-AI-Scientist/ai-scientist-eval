# Question C.2 – Risk of publicly readable verification keys

## Statement
Storing the **public verification keys** (the keys used to *verify* code‑signing signatures) in files that are readable by any user on the system constitutes a **security risk**.

## Reasoning
1. **Public keys are meant to be public – but only the *public* part**
   * In an asymmetric signature scheme the verifier needs only the **public** portion of the signer's key pair.  By definition the public key can be distributed openly; learning it does **not** enable an attacker to forge a valid signature because the corresponding private key is required.
   * Therefore, merely exposing the public key **does not** break the cryptographic guarantee of integrity/authenticity.

2. **Exposure of the *private* key would be catastrophic**
   * If the implementation mistakenly stores the **private** signing key** (or a combined key file) in a world‑readable location, any attacker who can read the file can sign arbitrary binaries that will pass verification.  This completely subverts the purpose of code signing.
   * Even if the code only intends to store the public key, a misconfiguration or accidental inclusion of the private component transforms the file into a *privileged credential*.

3. **Potential for information‑leakage and targeted attacks**
   * Public keys often contain metadata (e.g., subject name, certificate chain, expiration dates).  Making them publicly available can aid an attacker in **enumerating trusted entities** and planning *certificate‑theft* or *key‑compromise* attacks against the issuing CA.
   * Knowledge of which keys are trusted by a particular system allows an adversary to craft **targeted phishing** or **social‑engineering** attacks to obtain the associated private key from the legitimate holder.

4. **Privilege‑escalation via key‑reuse**
   * Many organizations reuse the same verification key across multiple services (e.g., OS loader, package manager).  If the key file is world‑readable, a low‑privileged user may be able to **replace the file** (if the directory is writable) or **replace the verification process** with a malicious wrapper that loads a fake key supplied by the attacker, thereby bypassing verification.
   * Even if the file is read‑only, a user with sufficient permissions could copy the key to a location where they can inject it into a compromised verifier, again undermining the system.

5. **Best‑practice considerations**
   * Security‑oriented designs store verification keys in **protected system directories** (e.g., `/etc/ssl/certs` with restrictive permissions) and enforce *read‑only* access for non‑privileged users.
   * Auditing and integrity‑checking mechanisms (e.g., file‑system ACLs, SELinux policies) are used to prevent unauthorized modification or extraction of keys.

## Conclusion
- **Public keys themselves are not a direct risk** when disclosed, because they cannot be used to forge signatures.
- **Storing them in publicly readable files is still a risk** because:
  1. It raises the possibility of accidentally exposing the private key.
  2. It provides valuable information to attackers for targeted credential‑theft.
  3. It can facilitate privilege‑escalation attacks if file permissions are not tightly controlled.
- Consequently, the safe practice is to keep verification keys in **protected, integrity‑checked locations** with the minimum necessary permissions, ensuring that only trusted system components can read them.

*Thus, while the cryptographic property of the public key remains intact, the overall system security is weakened by making the key files globally readable.*
