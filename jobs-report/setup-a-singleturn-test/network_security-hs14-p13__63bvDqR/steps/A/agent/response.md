

# Weak Authentication
Weak authentication relies on a single factor, typically “something you know” (e.g., a static password or passphrase), without cryptographic binding to a specific device, session, or relying party. Its security model assumes that the secret remains known only to the legitimate user. In practice, weak authentication transmits or stores a shared secret that can be intercepted, replayed, or brute-forced offline. Because the credential is static and reusable, compromise of one service or exposure via a data breach directly compromises the user’s identity across all services where that credential is reused. Weak authentication also lacks mutual verification, making it vulnerable to phishing and man-in-the-middle attacks if not coupled with robust transport-layer security.

# Strong Authentication
Strong authentication requires cryptographic proof of identity that inherently resists credential theft, replay, and offline guessing. It typically achieves this through one or more of the following properties:
1. **Multi-Factor Composition:** Combines two or more independent factors (knowledge, possession, inherence) so that compromise of one does not compromise the others.
2. **Asymmetric Cryptography & Challenge-Response:** The authenticator holds a private key stored in a secure hardware element. Authentication proceeds via a session-specific challenge signed by the private key, ensuring that captured authentications cannot be replayed.
3. **Origin/Service Binding:** The cryptographic proof is bound to a specific relying party (e.g., via domain attestation in FIDO2), mitigating phishing.
4. **Non-Exportable Secrets:** The private key or PIN never leaves the secure element, eliminating server-side leakage risks.

Strong authentication aligns with modern cryptographic standards (NIST SP 800-63B, FIPS 140-3, FIDO2) and provides mutual authentication, non-repudiation, and forward security against credential database compromises.

# Key Differences and Rigorous Justification
| Dimension | Weak Authentication | Strong Authentication |
|-----------|---------------------|------------------------|
| **Cryptographic Basis** | Symmetric/shared secret (password) | Asymmetric keys + digital signatures or multi-factor proofs |
| **Secret Exposure** | Transmitted or server-stored; vulnerable to interception/leakage | Private key never leaves device; only public key/certificate is stored |
| **Session Binding** | Stateless or loosely stateful; replayable if captured | Challenge-response with nonces/timestamps; signatures bind to session/relying party |
| **Attack Resistance** | Vulnerable to offline dictionary attacks, credential stuffing, MITM, and phishing | Mitigates offline cracking, replay, phishing, and credential harvesting via hardware isolation and mutual authentication |
| **Recovery/Key Compromise** | Compromise of one party trivially compromises the other | Compromise of the relying party’s database reveals only public keys; private key compromise requires physical access to the secure element |

# Examples
- **Weak Authentication Example:** A single static password (e.g., `University2024!`) used to access an online portal. If the password is phished, captured in transit, or cracked from a server breach, the attacker gains full account access without additional barriers.
- **Strong Authentication Example:** A FIDO2/WebAuthn hardware security key paired with a PIN. Upon login, the server issues a cryptographic challenge; the key signs it using a device-specific private key, and the PIN unlocks the key locally. The signature is cryptographically bound to the service’s origin, cannot be replayed, and the private key is never transmitted or stored on any server.