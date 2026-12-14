# Question C.1 – Why code signing is not a complete defense

Code signing solves the **authenticity** and **integrity** problem:

*Given a public verification key, any verifier can be convinced that a binary originated from the holder of the corresponding private key and that the binary has not been altered since it was signed.*

However, this property alone does **not** guarantee that the binary is benign.  Several independent reasons make code signing an incomplete defense against malware:

1. **Compromise of the signing key**
   * If the private key is leaked, stolen, or extracted from a compromised build server, an attacker can produce a perfectly valid signature for **any** malicious payload.  The verification step will succeed because the cryptographic problem (forge a signature without the private key) is no longer hard – the attacker now *has* the private key.
2. **Legitimate but malicious software**
   * A signed program may be intentionally malicious (e.g., a back‑door delivered by a legitimate vendor).  Signatures do not prove *good* intent, only that the code was produced by the key holder.  The verification step therefore cannot distinguish benign from malicious behaviour.
3. **Supply‑chain hijacking**
   * An attacker can compromise the development or build pipeline, insert malicious code, and then sign the resulting binary with the victim’s key (or a legitimately obtained certificate).  The signature validates the *process* but not the *content* after the compromise.
4. **Post‑verification modification**
   * Even if a binary is verified before execution, the attacker can modify it in memory (code injection, DLL hijacking, runtime patching) after the signature check has passed.  The signature only protects the *static* file, not the dynamic execution state.
5. **Policy bypasses and user decisions**
   * Operating‑system policies may allow users to override signature checks, or may not enforce signing for all privilege levels (e.g., scripts, interpreted code).  An attacker can exploit such gaps to execute unsigned or re‑signed malware.

In summary, digital signatures solve the **cryptographic problem of unforgeable authentication** (no one can create a valid signature without the private key).  They do **not** solve the **malware problem** of *ensuring the signed code is trustworthy*.  Because keys can be compromised, malicious actors can obtain valid signatures, and runtime modifications can invalidate the static guarantee, code signing must be combined with additional mitigations (behavioral analysis, sandboxing, revocation, secure supply‑chain practices) to form an effective defense.
