The user wants me to answer Question C of an Applied Cryptography exam about TLS.
Question C asks about the TLS Handshake Protocol's cipher suite negotiation feature:
- What it accomplishes
- Why it is important
- How it is performed in TLS

I need to write a rigorous answer in Markdown format, to be saved as `/app/answers/C.md`.
Since I cannot run tools, I will just output the content that should be in the file.

Key points to cover:
1. What it accomplishes: Agrees on a set of cryptographic algorithms (cipher suite) for the session. This includes key exchange algorithm, authentication algorithm, bulk encryption algorithm, and MAC/hash algorithm.
2. Why it is important: Allows flexibility and backward/forward compatibility. Clients and servers may support different sets of algorithms based on their capabilities, security policies, and regulatory requirements. Ensures both parties use mutually supported and preferred secure algorithms. Prevents downgrade attacks when combined with mechanisms like TLS 1.3's signature_algorithms extension or earlier versions' fixed handshake structures, but mainly it allows negotiation of the strongest mutually supported security level.
3. Mechanism: In TLS 1.2 and earlier, the client sends a `ClientHello` containing a list of supported cipher suites (and optionally version, random bytes, extensions). The server selects one from the list that it also supports and prefers, sends it back in the `ServerHello`. In TLS 1.3, cipher suite negotiation is simplified; the client lists suites, the server picks one and confirms in `ServerHello`. Additional parameters like key share are exchanged in subsequent messages. The selected cipher suite dictates the cryptographic parameters for the rest of the handshake and the record layer.

Let's structure the answer clearly:
- **What it accomplishes**: Define cipher suite (key exchange, authentication, encryption, MAC/hash). Explain that negotiation establishes a mutually agreed-upon set of cryptographic algorithms to secure the subsequent communication.
- **Why it is important**: Flexibility across different implementations and hardware capabilities. Security policy enforcement (e.g., disabling weak algorithms like RC4 or MD5). Backward/forward compatibility. Ensures optimal security level by choosing the strongest mutually supported suite.
- **Mechanism**: Describe the exchange. ClientHello includes a list of supported cipher suites (ordered by preference). ServerHello selects one from the client's list that is also supported by the server, sends it back. Both parties then use this negotiated suite for key derivation, handshake encryption (in TLS 1.3), and record layer encryption/MAC. Mention that the order of the list indicates client preference, but server may override based on its own policy (though in TLS 1.3 server should respect client order or at least pick from top supported). Actually, TLS 1.3 requires the server to pick the first suite from the client's list that it supports.

Let's refine the mechanism description to be accurate for TLS generally (focusing on standard TLS 1.2/1.3):
In `ClientHello`, the client sends a list of cipher suites ordered by preference.
The server examines the list and selects one cipher suite that it supports and agrees to use according to its own security policies.
The server sends the selected cipher suite in the `ServerHello` message.
This negotiated suite determines the algorithms for:
- Key exchange and authentication (e.g., RSA, DHE, ECDHE)
- Bulk data encryption (e.g., AES-GCM, ChaCha20-Poly1305)
- Pseudorandom function (PRF) or key derivation function (e.g., HKDF in TLS 1.3)
- Integrity protection (MAC or AEAD)

Importance details:
- Heterogeneous environments: different clients/servers have different crypto capabilities.
- Security hardening: allows disabling known-vulnerable algorithms (e.g., SSLv2/v3, RC4, 3DES, SHA-1).
- Performance optimization: allows choosing hardware-accelerated algorithms (e.g., AES-NI).
- Compliance: meets regulatory requirements.

I will write this out carefully in Markdown.
Check point values: 4 points. So a concise but complete answer is appropriate.

Structure:
**Accomplishment:** ...
**Importance:** ...
**Mechanism:** ...

Draft:
**What it accomplishes:**
Cipher suite negotiation establishes a mutually agreed-upon set of cryptographic algorithms that will secure the TLS session. A cipher suite specifies four core components: (1) a key exchange algorithm (e.g., ECDHE, RSA), (2) an authentication algorithm (e.g., RSA, ECDSA, or shared with key exchange), (3) a bulk symmetric encryption algorithm (e.g., AES-GCM, ChaCha20-Poly1305), and (4) a message authentication code (MAC) or pseudorandom function (PRF) for integrity. By negotiating these parameters, both the client and server ensure they will use compatible algorithms for deriving traffic keys and protecting application data.

**Why it is important:**
1. **Interoperability & Flexibility:** Clients and servers may run on diverse hardware with varying cryptographic capabilities. Negotiation allows them to automatically find a compatible set of algorithms without manual configuration.
2. **Security Policy Enforcement:** Administrators can disable weak or deprecated algorithms (e.g., RC4, 3DES, MD5/SHA-1 hashes) on the server side. Negotiation ensures the server never forces an insecure algorithm on a client, while also allowing the client to avoid unsupported ciphers.
3. **Optimal Security & Performance:** The client can list ciphers in order of preference, typically prioritizing the strongest available. This allows the session to use the highest security level supported by both parties, while also enabling hardware-accelerated ciphers for performance optimization.

**Mechanism in TLS:**
1. The client initiates negotiation by sending a `ClientHello` message containing a list of supported cipher suites, ordered by the client's preference.
2. The server receives the list and iterates through it to find the first cipher suite that it also supports and that complies with its local security policies.
3. The server sends a `ServerHello` message containing the single selected cipher suite from the client's list. (In TLS 1.3, the server is cryptographically required to select the first supported suite from the client's list to prevent downgrade attacks, whereas earlier versions allowed server preference overrides).
4. Once the cipher suite is agreed upon, both parties use the specified algorithms for the remainder of the handshake (e.g., generating premaster secrets, deriving master secrets/traffic keys) and for encrypting/authenticating all subsequent TLS Record Layer traffic.

This covers all parts rigorously. I will output exactly this content as the answer file.
Format: Markdown.
Location: `/app/answers/C.md` (I will just provide the text, as per instructions "Your reply is saved verbatim as that file.")
I'll make sure it's well-formatted.
Ready. 
Self-Correction/Verification during thought:
- TLS 1.3 simplifies cipher suites to just AEAD + Hash, but the general concept remains. I'll keep it general but accurate for TLS as a whole.
- The mechanism description matches RFC 5246 (TLS 1.2) and RFC 8446 (TLS 1.3).
- Points allocation: 4 points usually means 1 point per sub-question + 1 for synthesis, or 1.3 each. The coverage is solid.
- I will output the markdown content directly.
All good.✅
Proceed. 
Output matches the draft. 
No extra text. 
Proceeds. 
[Output Generation] -> *Proceeds*
