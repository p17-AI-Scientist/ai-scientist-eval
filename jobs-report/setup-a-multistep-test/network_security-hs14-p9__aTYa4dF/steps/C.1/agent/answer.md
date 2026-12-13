**/app/answers/C.1.md**

# Why code‑signing is not a complete defence against malware  

Digital signatures solve the **authentication‑and‑integrity** problem:  

*Given a message (here: an executable) and a public verification key, anyone can check that the message was produced by the holder of the corresponding private key and that it has not been altered since it was signed.*  

Formally, a signature scheme \((\text{Gen},\text{Sign},\text{Verify})\) guarantees that an adversary who does **not** possess the private key cannot produce a pair \((m,\sigma)\) such that  

\[
\text{Verify}_{pk}(m,\sigma)=\text{true}
\]

except with negligible probability (the **unforgeability** property).  

While this property is essential for establishing *who* signed the code, it **does not** guarantee that the signed code is *harmless*. The following reasons explain why code‑signing alone cannot block malware:

| Reason | Explanation |
|--------|-------------|
| **Key compromise or theft** | If an attacker obtains the legitimate private signing key (through theft, insider leak, or a compromised Certificate Authority), they can produce valid signatures for arbitrary malicious binaries. The verification step will succeed because the cryptographic problem (unforgeability) is no longer satisfied – the attacker *does* have the private key. |
| **Supply‑chain / trusted‑signer abuse** | Malware can be introduced **before** signing (e.g., by an infected build server) or the attacker can convince a trusted developer to sign a malicious payload (e.g., via social engineering or a malicious plug‑in). The resulting binary bears a correct signature, yet it is malicious. |
| **Legitimate but dangerous functionality** | A signature proves only that the code originated from the key holder, not that the code’s behaviour is benign. A legitimate software vendor may ship an update that contains a backdoor or exploits; it will still verify correctly. |
| **Post‑verification modification** | Some platforms verify the signature **once** at load time and then allow the program to modify its own memory. An attacker can inject malicious code *after* verification (e.g., via a Just‑In‑Time compiler, self‑modifying code, or code injection) without breaking the original signature. |
| **User‑controlled trust decisions** | Users can be tricked into adding a malicious public key to their trust store, or they can disable signature verification altogether (common in development or “allow unsigned” settings). In such configurations the signature provides no protection. |
| **Expired or revoked certificates** | Even if a certificate is revoked, many systems fail to check revocation status in real time (CRL/OCSP latency). An attacker can reuse an old, now‑revoked signature to bypass verification. |

### Summary  

Signatures solve the **cryptographic problem of unforgeability** – they allow a verifier to confirm that a piece of code was signed by the holder of a particular private key and that the code has not been altered *since it was signed*. They **do not** solve the **malware detection** problem because:

1. **Possession of the private key** (or a trusted CA) enables the creation of arbitrarily malicious, correctly signed binaries.  
2. **Correctly signed code may still be malicious**; signatures convey provenance, not safety.  
3. **Runtime modifications** can invalidate the guarantee that the executed bytes are exactly those that were signed.  

Consequently, code‑signing must be combined with other controls (sandboxing, behavior monitoring, secure build pipelines, revocation checking, etc.) to form a robust defence against malware.
