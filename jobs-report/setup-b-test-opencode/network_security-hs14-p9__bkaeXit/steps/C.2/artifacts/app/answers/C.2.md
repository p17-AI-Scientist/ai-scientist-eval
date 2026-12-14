# Question C.2 – Publicly readable key storage: security analysis

In a signature‑verification subsystem the verifier needs **only the public verification key** (or the certificate containing it).  The private signing key must remain secret on the author’s side.  Whether storing the key material in a world‑readable file constitutes a risk therefore depends on **which key** is stored.

---

## 1. Storing *public* verification keys
* A public key is, by definition, intended to be distributed openly – its security relies on the difficulty of deriving the private counterpart from the public value (the underlying hard mathematical problem, e.g., RSA‑based factoring or ECC discrete‑log).  Making the verification key world‑readable does **not** weaken the cryptographic guarantee.
* The only downside is *operational*: an attacker can enumerate all accepted keys and target a specific one (e.g., by preparing a malicious binary that will be accepted only by a particular key).  This does not break the signature scheme itself.
* Consequently, publicly readable **public** keys are *not* a security risk in the cryptographic sense.

---

## 2. Storing *private* signing keys (or any secret material) in a publicly readable file
* The private key is the secret that solves the cryptographic problem solved by a signature: knowing the private key enables the creation of *valid* signatures for any binary.
* If such a key is placed in a file readable by any unprivileged user (or by a remote attacker via a mis‑configured service), the attacker can:
  1. **Forge signatures** for arbitrary malicious payloads that will pass verification because the forged signatures are generated with the compromised private key.
  2. **Undermine the trust model** of the entire system – every piece of software that relies on that verifier will now accept attacker‑controlled code.
* The breach is *catastrophic* because the attacker does not need to break the underlying hardness assumption (e.g., factoring a large RSA modulus); they simply read the secret that already solves the problem.

---

## 3. Edge cases – certificates containing the private key
* Some implementations mistakenly store a full X.509 *certificate* that includes the private key (a PKCS#12 bundle).  If the file is world‑readable, the same for‑ge of private‑key exposure applies.
* Even if the file contains only the *public* certificate, an attacker could use it to mount a *confusion* attack: submit a malicious certificate signed by a compromised CA that the verifier trusts, thereby expanding the set of acceptable keys.  This is a policy‑level risk, not a direct cryptographic one.

---

## 4. Practical consequences
* **Malware propagation** – an attacker can sign ransomware, trojans, or supply‑chain payloads with the leaked private key; the victim’s system will treat them as trusted.
* **Privilege escalation** – many OS kernels enforce that only binaries signed with a trusted key can be loaded into kernel space.  With the private key exposed, an attacker can load a malicious kernel module.
* **Loss of non‑repudiation** – the original signer can no longer prove they authored a particular binary, because the attacker could have produced a valid signature.

---

## 5. Verdict
*If the stored key material is **only the public verification key**, the practice is acceptable from a cryptographic standpoint, though it may aid reconnaissance.
*If the stored key material includes the **private signing key** (or a bundle that contains it), making it publicly readable is a severe security vulnerability: it completely defeats the purpose of signatures, because the attacker can now generate arbitrary valid signatures.

Hence, the security risk is **directly proportional to the confidentiality of the stored key**; exposing the private key is a critical flaw, while exposing the public key is benign.
