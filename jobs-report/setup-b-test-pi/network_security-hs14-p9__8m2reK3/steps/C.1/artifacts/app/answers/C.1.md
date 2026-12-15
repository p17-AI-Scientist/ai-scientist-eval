# Question C.1 – Why Code Signing Is Not a Complete Defense

### 1. What a digital signature guarantees
A code‑signing scheme is based on **public‑key cryptography**.  When the author signs a binary, the following cryptographic problem is solved:

*Given a message  \(m\) (the hash of the executable) and a public key \(PK\), verify that there exists a private key \(SK\) such that*  
\[\text{Sig}=\text{Sign}_{SK}(H(m))\]  
*and that \(\text{Verify}_{PK}(\text{Sig}, H(m)) = \text{true}\).*

In other words, a signature provides **integrity** (the file has not been altered) and **authenticity** (the holder of the matching private key produced the signature).  It does **not** assert anything about the *behaviour* of the signed program.

### 2. Attack vectors that bypass the guarantee
| Attack scenario | Why the signature does not help |
|-----------------|--------------------------------|
| **Stolen or compromised signing key** | An attacker who obtains the private key (through insider threat, key‑leak, or a compromised Certificate Authority) can sign arbitrary malicious binaries, producing a perfectly valid signature that verification will accept. |
| **Use of a legitimate signed stub** | Malware can embed a small, legitimately signed loader (e.g., a legitimate installer) and at runtime download or generate a malicious payload. The loader itself passes verification, but the later code is unchecked. |
| **Re‑signing with a rogue CA** | If a trusted root certificate authority issues a code‑signing certificate to an attacker (or is compromised), the attacker can produce signatures that the operating system treats as trusted. |
| **Signed updates that become malicious** | A software vendor may sign updates that later contain a backdoor (intentional or due to a supply‑chain breach). The signature still validates, yet the code is now harmful. |
| **Dynamic code generation / JIT** | Even a correctly signed binary may generate or load additional code at runtime (e.g., via `LoadLibrary`, `eval`, or JIT compilation). The generated code is unsigned and therefore not covered by the initial signature. |

### 3. Formal reasoning
The security property of a signature scheme can be expressed as:
\[\forall (m,\,\text{Sig}) \; \text{if } \text{Verify}_{PK}(\text{Sig}, H(m)) = \text{true} \; \Rightarrow \; \exists \; SK \text{ such that } \text{Sig}=\text{Sign}_{SK}(H(m)).\]
This statement **does not contain** a predicate about the *semantic safety* of \(m\).  Hence, a valid signature **only proves provenance**, not *maliciousness‑freeness*.

### 4. Conclusion
Code signing solves the **authentication/integrity problem** ("who signed this?" and "has it been changed?") but **does not solve** the problem of **ensuring the signed program is benign**.  Because attackers can obtain valid signatures, reuse legitimate signed components, or execute unsigned payloads after a trusted bootstrap, code signing alone cannot be relied upon as a comprehensive malware defense.
