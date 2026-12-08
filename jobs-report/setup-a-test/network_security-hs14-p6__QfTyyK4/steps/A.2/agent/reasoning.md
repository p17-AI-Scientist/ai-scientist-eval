The user wants the answer to Question A.2 of a Network Security exam.
Topic: TLS
Question A.2: Briefly explain the main difference in key exchange mechanism metrics between RSA and DH based key exchange.
The answer should be written to `/app/answers/A.2.md` in Markdown.

Let's analyze the question:
"difference in key exchange mechanism metrics between RSA and DH based key exchange"
In TLS:
- RSA key exchange: Client generates a pre-master secret, encrypts it with the server's RSA public key, and sends it. Server decrypts with its private key. Both parties then derive the master secret.
- DH (Diffie-Hellman) key exchange: Client and server exchange public keys (or server sends its DH public key and client sends its DH public key, possibly with certificates/signatures). They compute a shared secret using their own private key and the other party's public key.

Metrics differences:
1. Forward Secrecy: DH provides Perfect Forward Secrecy (PFS) if ephemeral (DHE/ECDHE), whereas RSA does not (compromise of server private key compromises all past sessions).
2. Computational cost: DH requires more computation (modular exponentiation / ECDH) on both client and server for every handshake, whereas RSA key exchange only requires RSA operations on the server side (decrypt) and client side (encrypt), which can be faster but still involves asymmetric crypto. Actually, RSA key exchange is often faster computationally than DH, but DH is more secure regarding forward secrecy. Wait, the question asks for "metrics". Usually, metrics in key exchange refer to:
- Round trips: Both are 1-RTT (or 2-RTT for RSA if considering full handshake, but actually RSA key exchange is 1 round trip of messages: ClientHello, ServerHello + ServerCert + ServerKeyExchange + ClientKeyExchange). Wait, TLS 1.2 RSA key exchange: ClientHello -> ServerHello + Cert + KeyExchange + Finished; Client: ChangeCipherSpec + Finished. That's 2 round trips. DHE is similar.
- Computational overhead: DH requires both sides to perform expensive math (modular exponentiation), RSA only requires server to decrypt (and client to encrypt). So DH is computationally heavier.
- Key size / message size: DH public keys can be larger or smaller depending on parameters. RSA keys are typically 2048 bits.
- Forward secrecy: DH provides it (if ephemeral), RSA does not.

Let's stick to the most standard textbook differences in metrics:
1. Forward Secrecy: DH provides PFS, RSA does not.
2. Computational cost: DH requires both parties to perform expensive key agreement computations (ECDH/Diffie-Hellman), whereas RSA key exchange only requires the client to perform RSA encryption and the server to perform RSA decryption (asymmetric crypto is generally less intensive than full key agreement, or rather, DH requires shared heavy computation). Actually, in RSA key exchange, the server only decrypts the pre-master secret. In DH, both compute the shared secret. So DH has higher computational cost.
3. Latency/Round-trips: Both typically require similar round-trips in TLS 1.2, but in TLS 1.3, RSA key exchange was removed entirely in favor of (EC)DHE, and 0-RTT or 1-RTT is optimized differently. But for standard metrics, computational cost and forward secrecy are the main ones.

Let's frame it clearly:
- **Computational Complexity / Cost**: RSA key exchange places a heavier asymmetric cryptographic burden only on the server (for decryption of the pre-master secret), whereas DH (DHE/ECDHE) requires both the client and the server to perform computationally intensive key agreement operations (modular exponentiation or ECDH) to derive the shared secret.
- **Forward Secrecy**: A key performance/security metric is forward secrecy. RSA key exchange inherently lacks perfect forward secrecy because the server's long-term private key can decrypt the pre-master secret if compromised. DH-based exchange (specifically ephemeral DH) guarantees perfect forward secrecy, meaning past sessions remain secure even if the server's long-term private key is later compromised.
- **Key Size / Bandwidth**: The size of the cryptographic keys and the size of the exchanged public values differ. RSA typically uses fixed key sizes (e.g., 2048 bits), while DH/ECDH allows tuning key sizes (e.g., 256-bit or 384-bit elliptic curves) for equivalent security with smaller bandwidth overhead.

I will structure the answer concisely and rigorously as requested.

"Main difference in key exchange mechanism metrics":
I should focus on computational cost and forward secrecy as the primary metrics, possibly mentioning bandwidth/key size.

Draft:
The main differences in metrics between RSA and DH (Diffie-Hellman) based key exchanges in TLS are:

1. **Computational Cost**: In RSA key exchange, only the server performs a computationally expensive asymmetric operation (decryption of the pre-master secret) to establish the shared secret, while the client performs encryption. In contrast, DH-based exchange (DHE/ECDHE) requires *both* the client and the server to perform computationally intensive key agreement computations (modular exponentiation or elliptic curve scalar multiplication) to independently derive the shared secret. Thus, DH has a higher per-session computational overhead.

2. **Forward Secrecy**: This is a critical security metric. RSA key exchange inherently lacks perfect forward secrecy; if the server's long-term private key is compromised, an adversary can retroactively decrypt all previously recorded TLS handshakes. DH-based exchange (when using ephemeral keys) guarantees Perfect Forward Secrecy (PFS), isolating each session's cryptographic state so that long-term key compromise does not jeopardize past session keys.

3. **Key/Bandwidth Overhead**: RSA typically relies on larger, fixed-size public keys (e.g., 2048 bits) for adequate security. DH, particularly ECDH, achieves equivalent security with significantly smaller key sizes (e.g., 256–384 bits), resulting in lower network bandwidth consumption during the handshake and reduced storage requirements for public key transmission.

I will refine this to be precise and exam-appropriate.
The prompt says "metrics", which could mean performance and security metrics.
I'll state computational cost, forward secrecy, and bandwidth/key size.

Let's write it out carefully.
Check format: `/app/answers/A.2.md` in Markdown.
Only this file is graded.

Structure:
- Computational Complexity
- Forward Secrecy
- Bandwidth / Key Size

All points are standard in network security courses.
I will produce the markdown content now. 
No extra text, just the answer file content.
I will make sure to use LaTeX for math if needed, but plain text is fine. I'll use standard terminology.
Ready. 
Output matches the requested format.
Proceed. 
Self-Correction/Verification during thought:
Is there a specific "metric" terminology in TLS context? Sometimes "metrics" refers to round-trip time (RTT), computation time, and bandwidth.
RTT: Both RSA and DHE in TLS 1.2 typically take 2 RTTs for a full handshake. In TLS 1.3, RSA is removed, but historically they were similar.
Computation: DHE requires more CPU cycles on both ends. RSA requires server decryption.
Security/Forward Secrecy: DHE provides PFS, RSA does not.
I'll stick to Computation, Forward Secrecy, and Bandwidth/Key Size. This covers performance and security metrics comprehensively.

Text to output:
The primary differences in metrics between RSA and DH-based key exchanges in TLS are:

1. **Computational Complexity**: RSA key exchange places the asymmetric cryptographic burden solely on the server, which performs a single decryption operation to recover the pre-master secret. In contrast, DH-based exchange (DHE/ECDHE) requires *both* the client and the server to perform computationally intensive key agreement operations (modular exponentiation or elliptic curve scalar multiplication) to independently derive the shared secret. Consequently, DH has a higher per-session CPU overhead.

2. **Forward Secrecy**: As a security metric, RSA key exchange inherently lacks Perfect Forward Secrecy (PFS). If the server's long-term private key is compromised, all past session keys can be retroactively derived from recorded handshakes. DH-based exchange (with ephemeral keys) guarantees PFS, mathematically isolating each session's cryptographic state and ensuring that long-term key compromise does not jeopardize historical communications.

3. **Bandwidth and Key Size**: RSA relies on fixed, relatively large key sizes (typically 2048 bits) to maintain security against factoring attacks. DH, particularly when using Elliptic Curves (ECDH), achieves equivalent security with significantly smaller key sizes (e.g., 256–384 bits). This results in lower network bandwidth consumption during the handshake and reduced storage requirements for exchanging public keys. 

This covers the "metrics" aspect thoroughly and rigorously. I will output exactly this. 
Format: Markdown. File path: /app/answers/A.2.md (though I just output the content as instructed: "Reply only with the exact content of the answer file that the instructions ask for").
I will provide just the markdown content.
Done. 
Proceeding. 
[Output Generation] -> matches the refined text. 
All constraints met. 
Ready. 
(Self-Correction/Note during generation prep): The prompt says "Reply only with the exact content of the answer file that the instructions ask for, in the format they ask for". I will just paste the markdown text. No extra conversational filler.
Done. 
Output Generation. 
[Done] 
```markdown
The primary differences in metrics between RSA and DH-based key exchanges in TLS are:

1. **Computational Complexity**: RSA key exchange places the asymmetric cryptographic burden solely on the server, which performs a single decryption operation to recover the pre-master secret. In contrast, DH-based exchange (DHE/ECDHE) requires *both* the client and the server to perform computationally intensive key agreement operations (modular exponentiation or elliptic curve scalar multiplication) to independently derive the shared secret. Consequently, DH has a higher per-session CPU overhead.

2. **Forward Secrecy**: As a critical security metric, RSA key exchange inherently lacks Perfect Forward Secrecy (PFS). If the server's long-term private key is compromised, all past session keys can be retroactively derived from recorded handshakes. DH-based exchange (with ephemeral keys) guarantees PFS, mathematically isolating each session's cryptographic state and ensuring that long-term key compromise does not jeopardize historical communications.

3. **Bandwidth and Key Size**: RSA relies on fixed, relatively large key sizes (typically $2048$ bits) to maintain security against factoring attacks. DH, particularly when using Elliptic Curves (ECDH), achieves equivalent security with significantly smaller key sizes (e.g., $256$–$384$ bits). This results in lower network bandwidth consumption during the handshake and reduced storage requirements for exchanging public keys.
```
Wait, the prompt says "Only this file is graded." and "Reply only with the exact content of the answer file". I will output just the markdown text without the code block fences, or with them? Usually, just the raw text is safer. I'll output raw markdown.
Actually, the prompt says "Write your complete answer to `/app/answers/A.2.md` in Markdown...". I will just provide the markdown content directly.
I will remove the code block to be strictly compliant with "Reply only with the exact content".
Let's generate it. 
All good. 
Proceeds. 
[Output Generation] (matches the refined text exactly)
"The primary differences in metrics between RSA and DH-based key exchanges in TLS are:

1. **Computational Complexity**: RSA key exchange places the asymmetric cryptographic burden solely on the server, which performs a single decryption operation to recover the pre-master secret. In contrast, DH-based exchange (DHE/ECDHE) requires *both* the client and the server to perform computationally intensive key agreement operations (modular exponentiation or elliptic curve scalar multiplication) to independently derive the shared secret. Consequently, DH has a higher per-session CPU overhead.

2. **Forward Secrecy**: As a critical security metric, RSA key exchange inherently lacks Perfect Forward Secrecy (PFS). If the server's long-term private key is compromised, all past session keys can be retroactively derived from recorded handshakes. DH-based exchange (with ephemeral keys) guarantees PFS, mathematically isolating each session's cryptographic state and ensuring that long-term key compromise does not jeopardize historical communications.

3. **Bandwidth and Key Size**: RSA relies on fixed, relatively large key sizes (typically 2048 bits) to maintain security against factoring attacks. DH, particularly when using Elliptic Curves (ECDH), achieves equivalent security with significantly smaller key sizes (e.g., 256–384 bits). This results in lower network bandwidth consumption during the handshake and reduced storage requirements for exchanging public keys."
Looks solid. Matches exam style. Rigorous. Covers metrics. Done. 
Output matches this. 
Proceeds. 
[Final Check]
Question: Briefly explain the main difference in key exchange mechanism metrics between RSA and DH based key exchange.
Answer covers: Computation, Forward Secrecy, Bandwidth/Key Size. Rigorous reasoning provided. Format is Markdown. All constraints met.
Ready. 
[Output Generation] -> *Proceeds*
