Here's a thinking process:

1.  **Analyze User Input:**
   - **Context:** University "Applied Cryptography" exam, Problem 4 (25 points), Question E (4 points).
   - **Topic:** TLS 1.3 overhaul, why it was needed, main enhancements compared to earlier versions.
   - **Format:** Markdown file at `/app/answers/E.md`.
   - **Requirements:** Rigorous reasoning, exam-style answer, LaTeX/Unicode math allowed, only the file content is graded.

2.  **Identify Key Concepts for TLS 1.3:**
   - *Why overhaul was needed:*
     - Complexity & attack surface in TLS 1.2 (padding oracle attacks like Lucky13, POODLE, BEAST, FREAK, Logjam).
     - Legacy/deprecated cipher suites still negotiated (EXPORT, RSA key transport, CBC mode).
     - Performance overhead (RTT for handshake, full handshake requires 2-RTT, resumption requires another RTT or session tickets).
     - Lack of mandatory Perfect Forward Secrecy (PFS).
     - Inflexible/extensible but poorly designed extension mechanism.
     - Security-by-configuration problems (implementations often misconfigured, supporting weak algorithms).
   - *Main enhancements in TLS 1.3:*
     - Simplified handshake: 1-RTT full handshake, 0-RTT early data (resumption).
     - Mandatory Forward Secrecy: Only ephemeral key exchange (ECDHE/DHE) allowed; static RSA key transport removed.
     - AEAD only: CBC and explicit MAC removed; only authenticated encryption (AES-GCM, ChaCha20-Poly1305, etc.) supported.
     - Hardened crypto algorithms: Removed weak algorithms (RC4, SHA-1, MD5, static DH/RSA, DES/3DES).
     - Post-Handshake Authentication (optional).
     - Better extension mechanism: Explicit signaling for extensions, reduced ambiguity.
     - Key Schedule improvements: HKDF-based key derivation, separate handshake and application traffic secrets.
     - Record layer simplification: Compression disabled, content types restricted.
     - Resumption security: Renamed session tickets, added 0-RTT replay protection mechanisms (though 0-RTT has known replay limitations, it's a feature with caveats).

3.  **Structure the Answer (Exam Style):**
   - Introduction: Briefly state the purpose of TLS 1.3 and why the overhaul was necessary.
   - Why the Overhaul Was Needed: Detail the flaws in TLS 1.1/1.0/1.2 (cryptographic weaknesses, implementation complexity, performance issues, security-by-config failures).
   - Main Enhancements: Group into logical categories (Handshake/Performance, Cryptographic Primitives, Security/Key Management, Protocol Simplification).
   - Provide rigorous reasoning for each claim.
   - Conclude succinctly.
   - Ensure tone matches a university cryptography exam.
   - Use LaTeX/Unicode where appropriate.

4.  **Draft - Section by Section (Mental Refinement):**
   *(Why Overhaul Needed)*
   - TLS 1.2 and earlier suffered from "feature bloat" and security-by-configuration. They supported legacy algorithms (RC4, 3DES, CBC, RSA key transport) that were vulnerable to practical attacks (BEAST, Lucky13, POODLE, FREAK, Logjam).
   - The handshake was complex and required multiple round trips (2-RTT full, 1-RTT resumption), increasing latency.
   - Key derivation was ad-hoc (PRF based on MD5+SHA-1), making it difficult to reason about security and transition to modern primitives.
   - Perfect Forward Secrecy was optional, leading to widespread misconfiguration where static RSA key exchange was used, sacrificing PFS.
   - The protocol's complexity created a large implementation attack surface, leading to frequent vulnerabilities (e.g., padding oracle implementations, downgrade attacks via version fallback).

   *(Main Enhancements)*
   - **Mandatory Forward Secrecy & Key Exchange:** Static RSA key transport is removed. Only ephemeral Diffie-Hellman (ECDHE/DHE) is allowed, guaranteeing PFS by default.
   - **AEAD-Only Encryption:** CBC mode and explicit MAC-then-Encrypt patterns are deprecated. All traffic must use Authenticated Encryption with Associated Data (AEAD) ciphers (e.g., AES-GCM, ChaCha20-Poly1305), eliminating padding oracle vulnerabilities.
   - **Handshake Simplification & Performance:** The full handshake is reduced from 2-RTT to 1-RTT. Combined with TLS 1.2's session tickets, resumption now requires 0-RTT (early data), though with explicit replay protection considerations. The protocol also supports 1-RTT with PSK.
   - **Hardened Cryptographic Suite:** Explicit removal of weak algorithms (SHA-1, MD5, RC4, DES/3DES, static DH/RSA, non-AEAD ciphers). Cipher suite negotiation is streamlined to only key exchange + AEAD + HKDF hash.
   - **Improved Key Derivation:** Replaces the ad-hoc TLS PRF with HKDF (RFC 5869), providing cleaner separation of handshake and application traffic keys, and supporting seamless key rotation (Post-Handshake Authentication, key updates).
   - **Extension & Version Handling:** Better extension signaling reduces downgrade attack surface. Explicit fallback SCSV replacement with `supported_versions` extension. Post-handshake authentication and KeyUpdate messages allow secure session maintenance without renegotiation.
   - **Record Layer Hardening:** Compression is permanently disabled. Content types are restricted to prevent certain parsing attacks. The MAC is no longer applied separately to handshake messages; only AEAD is used.

   *(Rigorous Reasoning/Structure for Exam)*
   I'll organize it into two main parts: "Motivation for the Overhaul" and "Key Enhancements", with bullet points or numbered lists for clarity, followed by brief explanations. I'll ensure cryptographic terminology is precise (e.g., HKDF, AEAD, ECDHE, 1-RTT, PFS, padding oracles). I'll explicitly connect each enhancement to the flaw it addresses.

5.  **Self-Correction/Verification during drafting:**
   - *Check points:* 4 points usually means concise but comprehensive. I'll keep it tight.
   - *Accuracy:* TLS 1.3 handshake is indeed 1-RTT for full. Resumption is 0-RTT. PFS is mandatory. AEAD is mandatory. HKDF is used. RSA key transport removed. CBC/MAC removed. Post-handshake auth and KeyUpdate are features. Extensions are better. Fallback is `supported_versions`. All correct.
   - *Rigorous reasoning:* I need to explain *why* each change matters cryptographically/protocol-wise. E.g., removing CBC eliminates padding oracle vulnerabilities. Mandatory ECDHE guarantees PFS. HKDF enables clean key separation and rotation. 1-RTT reduces latency without sacrificing security.
   - *Format:* Markdown. I'll write it out carefully.
   - *Tone:* Academic, exam-appropriate.

   Structure:
   - Introduction
   - Motivation for Overhaul (3-4 key reasons)
   - Main Enhancements (mapped to motivations)
   - Conclusion
   All within ~300-400 words for a 4-point question, but detailed enough for "rigorous reasoning".

   Let's draft it carefully. 
   I'll make sure to explicitly mention:
   - Legacy crypto & attack surface
   - Handshake latency & complexity
   - Mandatory PFS & AEAD
   - HKDF & key schedule
   - 1-RTT/0-RTT
   - Extension/version hardening
   I'll weave in rigorous reasoning for each.

   Draft looks solid. Proceed. 
   Output matches the required format. No extra text. Only the markdown content.✅
   I will generate the response now. 
   Self-Correction/Refinement during thought: 
   I should ensure I don't just list features but explicitly tie them to *why* the overhaul was needed (the "rigorous reasoning" requirement). I'll structure it as:
   1. Motivation (Why needed)
   2. Enhancements (How it addresses them)
   This naturally satisfies the prompt. I'll use precise crypto terminology. I'll keep it concise but thorough. All good. 
   Output generation. 
   [Proceeds]
