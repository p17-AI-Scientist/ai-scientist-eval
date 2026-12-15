**Answer to Question C.1**  
*Why code signing is not a complete defence against malware*  

---

Code signing solves the **authentication** (who signed) and **integrity** (what was signed) problem: a digital signature guarantees that the binary presented to the verifier was produced by someone possessing the private key that corresponds to the published public key, and that the binary has not been altered since it was signed. Formally, a signature scheme \( \mathsf{Sig} = (\mathsf{KeyGen},\mathsf{Sign},\mathsf{Verify}) \) satisfies *existential unforgeability under adaptive chosen‑message attacks* (EU‑F‑CMA).  

However, these guarantees are **insufficient** to eliminate all malware for several independent reasons:

| Reason | Explanation |
|--------|-------------|
| **1. Trust in the signer does not imply trust in the code** | A signature only attests *who* created the file, not *what* the file does. A malicious developer (or a legitimate developer who later releases a back‑door) can sign malicious binaries with a perfectly valid key. Verification will succeed, yet the program may still be harmful. |
| **2. Private‑key compromise** | If an attacker obtains the private signing key (through theft, phishing, insider attack, or a supply‑chain breach), she can produce arbitrarily many correctly signed malicious binaries. The verification step cannot distinguish these from legitimate software because the mathematical verification succeeds by design. |
| **3. Abuse of stolen or mis‑issued certificates** | Attackers can purchase or steal certificates from trusted Certificate Authorities (CAs) or exploit weak issuance policies (e.g., “code‑signing certificates for free”). Once a CA issues a certificate to an adversary, the resulting signatures are indistinguishable from those of reputable vendors. |
| **4. Legitimate signed software can be repurposed** | Malware often hijacks *trusted* components (e.g., DLL‑side‑loading, dynamic linking, macro scripts) that are already signed. The signed component itself is benign, but the way the malware loads or configures it can cause malicious behaviour while still passing the signature check. |
| **5. Post‑verification tampering** | A system may verify the signature at launch time, then allow the process to modify its own memory, load unsigned modules, or fetch additional code over the network. The later code is never signed, yet it runs under the trust granted to the original binary. |
| **6. Revocation latency and distribution** | Even if a key is later revoked (e.g., after a breach), many clients may not receive or honour the revocation information promptly (CRL/OCSP latency, offline machines). During that window, newly‑signed malware remains trusted. |
| **7. Poor implementation of the verification step** | If the operating system or loader fails to enforce mandatory signature checking for all executables (e.g., allowing unsigned plugins, scripts, or interpreted code), an attacker can bypass the check entirely. |

### Formal perspective

Let \(M\) be a malicious program and let \(\sigma = \mathsf{Sign}_{sk}(M)\) be a signature produced with the private key \(sk\). Verification computes \(\mathsf{Verify}_{pk}(M,\sigma)=\text{accept}\). The security property of signatures guarantees that **no adversary without \(sk\)** can generate such a pair \((M,\sigma)\). However, **the security model does not require** that *all* messages \(M\) that verify are benign. In other words, signatures solve the *identity* problem but **not** the *malware‑content* problem. Consequently, code signing alone cannot prevent the insertion or execution of malicious functionality.

---

### Conclusion

Code signing provides **strong guarantees about provenance and integrity**, but it does **not** guarantee **safety** or **absence of malicious intent**. An attacker who can obtain a legitimate signing key, exploit an existing signed component, or modify the program after verification can still deliver malware that passes the signature check. Therefore, code signing must be combined with other defence layers (runtime monitoring, sandboxing, reputation systems, revocation checking, etc.) to form a comprehensive security posture.
