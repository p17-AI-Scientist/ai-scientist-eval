The user wants me to answer Question A.2 of a university "Network Security" exam.
Topic: TLS (8 points)
Question A.2 (1 point)
Question: Briefly explain the main difference in key exchange mechanism metrics between RSA and DH based key exchange.
Submit to: /app/answers/A.2.md
Format: Markdown, rigorous reasoning.

Let's break down the question: "main difference in key exchange mechanism metrics between RSA and DH based key exchange."
What are "metrics" in this context? Usually, it refers to security properties (like PFS), computational cost, bandwidth/overhead, or key management. Given it's a follow-up to A.1 about PFS, PFS is the most likely intended answer, but I should also mention computational overhead and flexibility.
Wait, "key exchange mechanism metrics" might specifically refer to the mathematical foundation (asymmetric encryption vs. key agreement), or performance/security trade-offs.
Actually, in TLS context:
RSA key transport: The client generates the pre-master secret, encrypts it with the server's RSA public key, and sends it. The server decrypts with its private key.
DH key exchange: Both parties contribute to the shared secret.
Difference in metrics:
1. Forward Secrecy: RSA does NOT provide PFS. DH (DHE/ECDHE) DOES provide PFS.
2. Computational Cost: RSA key transport involves one RSA operation on the server side (decryption) and one on the client side (encryption). Ephemeral DH involves expensive modular exponentiations or elliptic curve multiplications on *both* sides for *every* handshake. So DH is generally more computationally expensive per handshake, but provides PFS.
3. Key Management: RSA uses a fixed long-term key for encryption/decryption. DH uses ephemeral keys that change every session.
Let's stick to the most standard "metric" comparison in TLS: Forward Secrecy and Computational Performance/Overhead.

Wait, the prompt says "metrics". It might mean "characteristics" or "properties". I will cover:
- Forward Secrecy (security metric)
- Computational Overhead / Handshake Latency (performance metric)
- Key Flexibility / Rotation (operational metric)

Let's draft a rigorous answer.
Main difference:
1. **Forward Secrecy (Security Metric):** RSA key transport lacks perfect forward secrecy because compromising the server's long-term private key allows an attacker to decrypt all previously captured TLS traffic encrypted with that key. DH-based key exchange (specifically ephemeral DH, DHE/ECDHE) guarantees perfect forward secrecy, as session keys are derived from short-lived, per-session ephemeral keys that are never transmitted and destroyed after use.
2. **Computational Cost & Latency (Performance Metric):** RSA key exchange is computationally lighter for the server, requiring only a single RSA decryption operation per handshake. In contrast, DH-based exchange requires both the client and server to perform expensive mathematical operations (modular exponentiation or elliptic curve scalar multiplication) to generate and exchange ephemeral public keys, resulting in higher CPU usage and slightly increased handshake latency, though this is mitigated by modern ECDHE.
3. **Key Rotation & Flexibility:** RSA relies on a fixed long-term key pair for the duration of its certificate validity. DH allows independent rotation or generation of key pairs per session without reissuing certificates or changing long-term configuration, enhancing operational security.

I will structure it clearly, addressing the prompt's request for "rigorous reasoning".

Check constraints: "Write your complete answer to `/app/answers/A.2.md` in Markdown... Give rigorous reasoning for each claim... Only this file is graded."
Since I can't actually write to the file system, I will just output the markdown content that should be in the file. Wait, the system prompt says "Your reply is saved verbatim as that file." So I just output the markdown text.

Let's refine the answer to be concise and hit the exact points expected in a university exam.
- Define the mechanisms briefly.
- Contrast them on Security (PFS) and Performance (Compute/Latency).
- Conclude.

Draft:
The primary difference in metrics between RSA key transport and DH-based key exchange (DHE/ECDHE) lies in **perfect forward secrecy (PFS)** and **computational overhead**.

1. **Security Metric: Perfect Forward Secrecy**
   - **RSA:** Lacks PFS. The client generates a pre-master secret, encrypts it with the server's long-term RSA public key, and transmits it. The server decrypts it with its long-term private key. If the server's long-term private key is compromised at any point in the future, an attacker can retroactively decrypt all recorded TLS sessions that used that key.
   - **DH (Ephemeral):** Guarantees PFS. Both parties generate fresh, short-lived key pairs for each handshake. The shared secret is derived mathematically from these ephemeral public keys without ever being transmitted. Once the session ends, the ephemeral private keys are securely erased. Compromising the server's long-term RSA key (used only for signing the DH exchange) does not reveal past or future session keys.

2. **Performance Metric: Computational Cost & Latency**
   - **RSA:** Highly efficient for the server, requiring only a single RSA decryption operation per handshake. It imposes minimal CPU overhead, making it favorable for high-throughput servers under heavy load, though it scales linearly with connection volume.
   - **DH:** Computationally heavier. Both the client and server must perform resource-intensive mathematical operations (modular exponentiation for DHE or elliptic curve scalar multiplication for ECDHE) to generate ephemeral keys and compute the shared secret. This increases handshake latency and CPU utilization per connection, although ECDHE significantly reduces this overhead compared to classic DHE.

3. **Operational Metric: Key Management & Flexibility**
   - **RSA:** Tied to the certificate's validity period. Changing the encryption key requires issuing and installing a new certificate.
   - **DH:** Decouples authentication from key exchange. Ephemeral keys are generated algorithmically per session, allowing seamless key rotation and algorithm agility without administrative intervention or certificate reissuance.

In summary, RSA prioritizes low computational overhead at the cost of long-term key security, while DH prioritizes forward secrecy and operational agility at the cost of higher per-handshake computation.

This covers the "metrics" thoroughly and rigorously. I will output exactly this markdown.
Wait, should I format it strictly as markdown? Yes.
Does it need any specific preamble? "Your reply is saved verbatim as that file." So I will just output the markdown content.
I'll review the exact wording of the prompt: "Briefly explain the main difference in key exchange mechanism metrics between RSA and DH based key exchange."
I think PFS and Computational Cost are the two main ones. I'll stick to that structure.
Ready.✅
Output matches the draft. 
Self-Correction/Verification during thought: 
Could "metrics" refer to something else? Like key length requirements? RSA usually needs larger keys for equivalent security (e.g., 2048-bit vs P-256 ECDHE ~112-bit). That's a metric (key size). But PFS and CPU are more central to TLS handshake mechanics. I'll briefly mention key size/security equivalence as a tertiary point if needed, but PFS and Compute are the standard exam answers. I'll stick to PFS and Compute/Overhead. The draft is solid.
Proceed. 
Output generation. 
[Note: I will output just the markdown text as requested.] 
Final check of the prompt: "Write your complete answer to `/app/answers/A.2.md` in Markdown... Give rigorous reasoning for each claim... Only this file is graded."
I will provide the markdown content directly.
Done. 
Output Generation. 
(Self-Correction/Refinement during drafting)
I should make sure the formatting is strictly Markdown. I will use headings and bullet points for readability. I will ensure the reasoning is explicit.
"The main difference in key exchange mechanism metrics between RSA key transport and DH-based key exchange (specifically ephemeral variants like DHE/ECDHE) centers on **Perfect Forward Secrecy (PFS)** and **Computational Overhead**."
Then breakdown.
Looks good. 
Proceeds. 
[Output Generation] -> *See response.* 
*(Note: The system instruction says "Your reply is saved verbatim as that file." I will just output the raw markdown.)*
All good. 
Proceeding. 
[Output]
The primary difference in key exchange mechanism metrics between RSA key transport and DH-based key exchange (specifically ephemeral variants like DHE/ECDHE) centers on **Perfect Forward Secrecy (PFS)** and **Computational Overhead**.

1. **Security Metric: Perfect Forward Secrecy**
   - **RSA:** Lacks PFS. The client generates a pre-master secret, encrypts it with the server's long-term RSA public key, and transmits it. The server decrypts it using its long-term private key. If the server's long-term private key is compromised at any point in the future, an attacker can retroactively derive the pre-master secret and decrypt all previously recorded TLS sessions that used that key.
   - **DH (Ephemeral):** Guarantees PFS. Both parties independently generate fresh, short-lived key pairs for each specific handshake. The shared secret is derived mathematically from the exchanged ephemeral public keys and is never transmitted over the network. After the handshake, the ephemeral private keys are securely erased from volatile memory. Consequently, compromising the server's long-term RSA key (which is used only for signing the DH parameters) does not reveal any historical or future session keys.

2. **Performance Metric: Computational Cost & Latency**
   - **RSA:** Highly efficient for the server side, requiring only a single RSA decryption operation per handshake. It imposes minimal CPU overhead, making it favorable for high-throughput servers under heavy load, though server CPU usage scales linearly with the number of concurrent connections.
   - **DH:** Computationally heavier. Both the client and server must perform resource-intensive mathematical operations—specifically modular exponentiation for DHE or elliptic curve scalar multiplication for ECDHE—to generate ephemeral public keys and compute the shared secret. This increases per-handshake latency and CPU utilization, although modern ECDHE significantly mitigates this overhead compared to classic DHE.

3. **Operational Metric: Key Management & Agility**
   - **RSA:** Cryptographically tied to the long-term certificate. Rotating the key exchange key requires issuing, distributing, and installing a new certificate, creating operational friction.
   - **DH:** Decouples authentication from key exchange. Ephemeral keys are generated algorithmically per session, allowing seamless cryptographic agility and key rotation without administrative intervention, certificate reissuance, or service downtime.

**Conclusion:** RSA optimizes for low computational overhead and handshake speed at the cost of long-term session security. DH-based exchange optimizes for forward secrecy and operational agility at the cost of higher per-connection computational resources.
