# Why Code Signing Is Not a Complete Defense Against Malware

## The Cryptographic Guarantee of Signatures

A digital signature solves the **authentication and integrity** problems, not the **trustworthiness** problem. Specifically:

- **Authentication:** The signature proves that the code was signed by the holder of a particular private key, and therefore originates from a specific entity (individual or organization). This is a guarantee of **provenance**.
- **Integrity:** The signature guarantees that the code has not been altered since it was signed. Any modification invalidates the signature.

Mathematically, if $m$ is the code, $H$ is a cryptographic hash function, and $(sk, vk)$ is a key pair, then a signature $\sigma = \text{Sign}_{sk}(H(m))$ can be verified by checking $\text{Verify}_{vk}(H(m), \sigma) = \text{true}$. A verifier can confirm that the signer (holder of $sk$) produced this exact $m$. **What the signature does *not* guarantee is that $m$ performs any desirable or benign function.**

## Why This Is Insufficient Against Malware

Code signing fails as a complete malware defense for several fundamental reasons:

### 1. Signed Code Can Be Malicious by Design

A malware author who possesses a valid code-signing certificate can sign their own malware. The signature verifies correctly — the code is *authentic* and *untampered* — but the program's behavior is entirely malicious. Code signing verifies **who wrote the code** and **that it has not changed since signing**, but it makes no assertion about **what the code does**. A Trojan horse that exfiltrates credentials, encrypts files for ransom, or opens a reverse shell is indistinguishable from a benign signed program based on the signature alone.

### 2. Compromised or Stolen Signing Certificates

Attackers frequently obtain code-signing certificates through:
- **Theft or compromise** of developer machines or CI/CD pipelines.
- **Social engineering** of certificate authorities (e.g., the 2020 Microsoft Azure DevOps compromise used stolen signing certificates to sign the well-known "Mimikatz" tool).
- **Purchase on the dark web** from insiders or compromised developers.

When an attacker uses a stolen certificate, the resulting malware passes signature verification just as well as legitimate software from that publisher.

### 3. Legitimate Tools Abused as Weapons (Living-off-the-Land)

Many system administration and development tools (PowerShell, WMI, `certutil`, `msbuild`, `sigcheck`) are legitimately signed by Microsoft or other vendors. Malware frequently uses these tools — known as Living-off-the-Land Binaries (LOLBins) — to perform malicious operations. Because they are signed and well-known, their use alone cannot be flagged as suspicious based on signature verification.

### 4. Certificate Revocation Latency

When a signing certificate is compromised, it must be revoked via Certificate Revocation Lists (CRL) or Online Certificate Status Protocol (OCSP). This process has **latency** — the malware may have already caused damage before revocation propagates. Moreover, signature verification systems often **cache** valid certificates and may not check revocation status in real time, especially on resource-constrained or offline systems.

### 5. Supply-Chain Attacks

Even if individual developers sign their own code correctly, a compromise at the supply chain level (a build server, a dependency library, or a publisher's signing infrastructure) produces malware that is **genuinely signed by the compromised entity**. The 2020 SolarWinds breach is a canonical example: attackers injected malicious code into the legitimate SolarWinds build process, so the resulting software carried a valid signature from SolarWinds' own certificates.

## Conclusion

Code signing solves **authenticity and integrity**, not **benign behavior**. It answers "Is this code from the claimed author and unmodified?" — but not "Is this code safe to run?" Malware authors simply sign their own malicious code (legitimately or through stolen certificates), making signature verification a necessary but insufficient defense. Effective malware defense requires layered approaches including behavioral analysis, sandboxing, least-privilege execution, and runtime monitoring.
