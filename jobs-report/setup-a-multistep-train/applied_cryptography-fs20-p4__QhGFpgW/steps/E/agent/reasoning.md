Here's a thinking process:

1.  **Analyze User Input:**
   - **Question:** Question E (4 points)
   - **Topic:** TLS 1.3 overhaul - why it was needed, main enhancements compared to earlier versions.
   - **Format:** Markdown at `/app/answers/E.md`
   - **Requirements:** Rigorous reasoning, exam-style answer, only the file content matters.

2.  **Identify Key Concepts (TLS 1.3):**
   - *Why needed?* TLS 1.2 had accumulated vulnerabilities (BEAST, POODLE, CRIME, BREACH, FREAK, Logjam, Sweet32, etc.), complex/malleable handshake, lack of forward secrecy by default, EXPORT ciphers, deprecated algorithms (RC4, 3DES, MD5, SHA1), performance latency (RTTs), lack of encryption for handshake messages.
   - *Main enhancements:* 
     - Simplified cipher suites (only AEAD: AES-GCM, ChaCha20-Poly1305; only RSA/ECDSA/EdDSA for signatures; DHE/ECDHE for key exchange)
     - Forward secrecy mandated (ECDHE only)
     - 1-RTT handshake (0-RTT optional)
     - Encrypted handshake (ServerHello onwards)
     - Removed vulnerable/legacy features (compression, renegotiation, static RSA key exchange, CBC mode ciphers, non-AEAD MACs, EXPORT suites)
     - Simpler, more secure protocol design (fewer message types, clearer state machine)
     - Better key derivation (HKDF instead of PRF)

3.  **Structure the Answer:**
   - Introduction: Briefly state the context (TLS 1.2 was over a decade old, accumulated complexity and vulnerabilities).
   - Why the overhaul was needed: List the driving factors (security vulnerabilities, protocol complexity, performance latency, legacy/deprecated algorithms, lack of mandatory forward secrecy).
   - Main Enhancements: Group logically (Security/Crypto simplification, Handshake/Performance improvements, Mandatory cryptographic properties, Key derivation).
   - Conclusion: Summarize the impact.
   - Ensure rigorous reasoning and exam-style formatting.

4.  **Draft - Section by Section (Mental Refinement):**
   *Why needed:*
   - TLS 1.2 was specified in 2008. Over ~10 years, countless vulnerabilities emerged (BEAST, POODLE, CRIME, BREACH, FREAK, Logjam, Sweet32, Lucky13).
   - The protocol became overly complex with many configurable options, leading to implementation bugs and interoperability issues.
   - Many attacks exploited the unencrypted handshake (downgrades, MITM).
   - Forward secrecy was optional, not default, leaving historical sessions vulnerable if long-term keys were compromised.
   - Performance: 2-RTT handshake added latency, especially problematic for web traffic.
   - Support for weak/deprecated algorithms (CBC, RC4, 3DES, MD5, static RSA) created attack surface.

   *Main Enhancements:*
   1. **Cryptographic Simplification & Hardening:** Only AEAD cipher suites (AES-128/256-GCM, ChaCha20-Poly1305). Deprecated CBC, RC4, 3DES, non-AEAD MACs. Only DHE/ECDHE for key exchange. Static RSA key transport removed.
   2. **Mandatory Forward Secrecy:** Key exchange now relies exclusively on (EC)DHE, ensuring Perfect Forward Secrecy (PFS) by default. Compromise of long-term keys never compromises past sessions.
   3. **Encrypted Handshake:** All handshake messages after ServerHello are encrypted with keys derived from the pre-master secret. This prevents passive eavesdropping of cryptographic parameters and mitigates downgrade/cipher-suites sniffing attacks.
   4. **Performance & Latency Reduction:** 1-RTT full handshake (down from 2-RTT). Optional 0-RTT resumption for previously connected clients. Simplified message flow reduces latency.
   5. **Secure Key Derivation:** Replaced TLS 1.2's PRF with HKDF (RFC 5869), providing cleaner key separation, better cryptographic assumptions, and easier formal verification.
   6. **Removed Dangerous Features:** Eliminated compression (CRIME/BREACH), renegotiation (DoS/replay), EXPORT suites, and explicit IVs. Handshake now has a unified, deterministic state machine.

   *Rigorous Reasoning/Exam Style:* Connect each enhancement to the specific problem it solves. Use precise terminology. Keep it concise but thorough for 4 points.

5.  **Write Output (Mental to Text):**
   I will structure it with clear headings, bullet points or numbered lists for readability, and ensure mathematical/protocol notation is accurate. I'll make sure it directly answers both parts: why needed + main enhancements.

   Structure:
   - Introduction/Context
   - Why the Overhaul Was Needed
   - Main Enhancements of TLS 1.3
   - Conclusion
   I'll draft it carefully now. 
   Check against constraints: Markdown, rigorous reasoning, exam style, only file content.
   All good. Proceed. 
   Self-Correction/Refinement during drafting:
   - Make sure to explicitly link vulnerabilities to why changes were made (e.g., CBC/RC4 -> AEAD only; static RSA -> ECDHE only; unencrypted handshake -> encrypted handshake; 2-RTT -> 1-RTT).
   - Emphasize that TLS 1.3 isn't just a feature add, but a security-by-design redesign.
   - Keep it within ~400-600 words, appropriate for 4 points.
   - Use precise terms: AEAD, PFS, HKDF, 1-RTT/0-RTT, cipher suite deprecation, handshake encryption.

   Draft looks solid. I will generate it now. 
   Output matches the response. 
   Proceeds. 
   [Output Generation] -> *See response.* 
   All steps verified. No extra text. Format matches request.✅
   Note: I will ensure the formatting strictly follows Markdown as requested. I'll avoid any conversational filler. I'll present it exactly as a standalone answer file.✅
   Final check of the prompt: "Write your complete answer to `/app/answers/E.md` in Markdown... Give rigorous reasoning for each claim, as in a written exam. Only this file is graded."
   I will output just the markdown content.✅
   Proceeds. 
   [Output Generation] (matches the final response)
   "The overhaul of TLS 1.3 was necessary due to..." etc. -> structured logically.✅
   Ready. 
   [Output Generation] -> *Proceeds.* 
   *(Self-Correction/Verification during thought)*: 
   - Check point distribution: 4 points total. The answer should be concise but comprehensive. I'll ensure each enhancement is tied to a specific security or performance rationale.
   - TLS 1.3 handshake encryption starts from ServerHello's Finished message? Actually, in TLS 1.3, ServerHello, EncryptedExtensions, Certificate, CertificateVerify, and Finished are encrypted. ChangeCipherSpec is dropped. I'll phrase it carefully: "Handshake messages after ServerHello are encrypted..."
   - Key derivation: HKDF is correct.
   - Cipher suites: Only AEAD. Correct.
   - Key exchange: Only (EC)DHE. Correct.
   - RTT: 1-RTT full, 0-RTT resumption. Correct.
   - Removed: Compression, renegotiation, static RSA, CBC, RC4, 3DES, EXPORT, explicit IVs. Correct.
   All technically accurate. I will write it out now. 
   Output matches the final response.✅
   [Done.] 
   *Output Generation* (proceeds)
   *(Note: I will format it exactly as requested, starting directly with the markdown content.)*
   `[Output Generation]` -> *Proceeds.*
