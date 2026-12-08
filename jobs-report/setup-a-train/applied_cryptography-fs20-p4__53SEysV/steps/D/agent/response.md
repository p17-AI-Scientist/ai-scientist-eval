

# Dangers of TLS EXPORT Cipher Suites

TLS EXPORT cipher suites are legacy configurations intentionally weakened to comply with historical U.S. cryptographic export regulations. Their continued support introduces severe, well-documented vulnerabilities that fundamentally undermine the security model of TLS. The primary dangers are:

## 1. Trivial Breakability of Cryptographic Parameters
EXPORT suites use deliberately truncated key lengths, typically **40-bit or 56-bit** for both key exchange and symmetric encryption. For example, `TLS_RSA_EXPORT_WITH_RC4_40_MD5` employs a 40-bit RSA key for key transport and a 40-bit RC4 stream cipher.
- **Key Space Exhaustion:** A 40-bit keyspace contains only $2^{40} \approx 1.1 \times 10^{12}$ possible keys. Modern commodity hardware (GPUs, FPGAs, or distributed botnets) can exhaust this space in seconds to minutes, completely breaking confidentiality.
- **Weak Asymmetric Cryptography:** The 512-bit RSA keys used in EXPORT key exchange can be factored in days using cloud computing resources (costing under \$100 in AWS credits). Once factored, the RSA private key is recovered, revealing the pre-master secret and allowing decryption of the entire session.

## 2. Vulnerability to Active Downgrade Attacks
Because EXPORT suites are often maintained for legacy compatibility, they create a critical **protocol downgrade vulnerability**.
- An active Man-in-the-Middle (MitM) attacker can intercept the `ClientHello` and `ServerHello` messages and strip all stronger cipher suites from the negotiation lists.
- The client and server, following standard negotiation rules, will then fall back to the highest-priority EXPORT suite supported by both parties.
- Once the connection is established under an EXPORT suite, the attacker can break the encryption in real-time, decrypting, modifying, and re-encrypting all application data without detection. This directly violates the confidentiality and integrity guarantees of TLS.

## 3. System-Wide Cryptographic Degradation: FREAK and Logjam
The existence of EXPORT suites forced cryptographic libraries to support weak parameters at the protocol level, leading to devastating systemic attacks:
- **FREAK (Factoring RSA Export Keys):** Exploited the fact that RSA EXPORT keys are only 512 bits. Attackers can precompute or compute RSA factorizations on-demand to extract the server's RSA private key, bypassing even modern TLS 1.2 security when a client accidentally negotiates an EXPORT suite.
- **Logjam:** Targeted EXPORT Diffie-Hellman suites. TLS implementations reused a small set of hardcoded 512-bit DH prime groups. Attackers can perform costly discrete-log precomputation once per prime group, then instantly compute shared secrets for any session using those groups. This compromises Perfect Forward Secrecy and enables real-time session decryption.

## 4. Erosion of Security Policy & Forward Secrecy
- **Disabling Modern Cryptographic Properties:** EXPORT suites typically rely on static key transport (RSA) rather than ephemeral key exchange (DHE/ECDHE), inherently providing no Perfect Forward Secrecy (PFS). Compromise of the long-term server key immediately compromises all past traffic.
- **Implementation Complexity & Attack Surface:** Supporting EXPORT suites forces TLS implementations to maintain fallback logic, weak KDF paths, and compatibility shims. This increases code complexity, introduces potential side-channel or implementation bugs, and complicates security auditing.
- **Violation of Security Goals:** EXPORT suites render encryption meaningless. When confidentiality can be broken with minimal computational effort, the protocol fails to provide the core security guarantees it was designed to enforce.

## Conclusion
Due to these dangers, EXPORT cipher suites have been explicitly deprecated in **RFC 7525** and are disabled by default in all modern TLS implementations. Their presence allows trivial key recovery, enables active MitM downgrade attacks, and fundamentally breaks the confidentiality, integrity, and authentication guarantees of the TLS protocol. Secure deployments must strictly enforce minimum key lengths (≥ 128-bit symmetric, ≥ 2048-bit RSA, or ≥ 256-bit ECC) and disable all legacy EXPORT cipher suites.