The user wants me to answer a specific question from a "Network Security" exam about TLS.
Question A.2 asks for the main difference between RSA and DH based key exchange mechanisms in TLS.
I need to write the answer in Markdown format and save it to `/app/answers/A.2.md`.
I cannot run tools, so I will just output the text that should be saved.

Key points to cover:
1.  **Key Exchange Mechanism**:
    *   RSA: Client generates a pre-master secret, encrypts it with the server's public key, and sends it to the server. Only the server can decrypt it with its private key.
    *   DH (Diffie-Hellman): Both parties generate ephemeral key pairs, exchange public keys, and independently compute a shared secret.
2.  **Perfect Forward Secrecy (PFS)**:
    *   RSA (static): No PFS. If the server's long-term private key is compromised later, all past sessions can be decrypted (assuming the client encrypted the pre-master secret with the static public key).
    *   DH (Ephemeral/DHE): Provides PFS. Ephemeral keys are discarded after the session. Compromising the long-term private key does not reveal past session keys.
3.  **Computational Overhead**:
    *   RSA: Server performs one decryption operation (expensive asymmetric operation). Client performs one encryption.
    *   DH: Both parties perform expensive asymmetric operations (modular exponentiation) to generate keys and compute the shared secret. Usually more computationally intensive for both parties compared to simple RSA key exchange.
4.  **Key Agreement vs Key Transport**:
    *   RSA is a key *transport* mechanism (client transports the secret to the server).
    *   DH is a key *agreement* mechanism (both parties contribute to the creation of the shared secret).

Let's structure the answer:
- State the fundamental difference: Key Transport (RSA) vs. Key Agreement (DH).
- Explain RSA mechanism briefly.
- Explain DH mechanism briefly.
- Highlight the critical difference regarding Perfect Forward Secrecy.
- Mention computational differences if relevant, but PFS and Transport vs Agreement are the main theoretical differences.

Drafting the response:
The main difference lies in how the shared secret is established and the resulting security properties regarding perfect forward secrecy (PFS).

1. **Transport vs. Agreement**:
   - **RSA** is a **key transport** mechanism. The client generates a random pre-master secret, encrypts it using the server’s long-term public key, and transmits it. The server decrypts it using its long-term private key. The client's contribution is solely the random value, and the server has no input in generating it.
   - **DH (Diffie-Hellman)** is a **key agreement** mechanism. Both the client and server contribute random values (ephemeral keys) to the process. They exchange public keys and independently compute the shared secret. Neither party transmits the secret itself.

2. **Perfect Forward Secrecy (PFS)**:
   - **Static RSA** key exchange lacks PFS. If an adversary records the handshake and later compromises the server’s long-term private key, they can decrypt the encrypted pre-master secret and recover the session keys for that recorded session.
   - **Ephemeral DH (DHE/ECDHE)** provides PFS. Because the private keys used to derive the shared secret are generated temporarily for each session and immediately discarded, compromising the server’s long-term private key later provides no information about past session keys.

3. **Computational Cost**:
   - RSA requires only one asymmetric operation on the server side (decryption) per handshake.
   - DH requires expensive asymmetric operations (modular exponentiation or elliptic curve scalar multiplication) on *both* the client and server sides to generate ephemeral keys and compute the shared secret.

This covers the rigorous reasoning requested. I will format it nicely in Markdown.

Let's refine the text for the final output.
"The primary difference between RSA and Diffie-Hellman (DH) based key exchange mechanisms in TLS lies in the method of shared secret generation and the resulting security property of Perfect Forward Secrecy (PFS)."
Then bullet points for Clarity.
- **Mechanism Type**: Transport vs Agreement.
- **PFS**: Static RSA vs Ephemeral DH.
- **Key Contribution**: Client-only vs Mutual.

I will formulate the response now.
No special tools needed. Just text generation.
Ensure the format is exactly what is asked: Markdown content for `/app/answers/A.2.md`.

Check constraints: "Write your complete answer to `/app/answers/A.2.md` in Markdown... Give rigorous reasoning..."
Since I cannot write files, I will output the content that *would* be in the file.

Content for A.2.md:
The primary difference lies in the fundamental nature of the cryptographic protocol: **Key Transport** (RSA) versus **Key Agreement** (DH), which dictates the presence of Perfect Forward Secrecy (PFS).

### 1. Mechanism of Shared Secret Establishment
*   **RSA (Key Transport)**: The client acts as the sole generator of the shared secret. It creates a random pre-master secret and encrypts it using the server’s long-term public key before transmission. The server then decrypts this value using its long-term private key. The server contributes no randomness to the creation of the key material.
*   **DH (Key Agreement)**: Both the client and server contribute to the shared secret. Each party generates a temporary (ephemeral) key pair, exchanges public keys, and independently computes the shared secret from the partner's public key and their own private key. The shared secret is never transmitted over the network.

### 2. Perfect Forward Secrecy (PFS)
*   **RSA**: Static RSA key exchange **does not provide PFS**. If an attacker records the encrypted pre-master secret during a handshake and later compromises the server's long-term private key, they can decrypt the recorded secret and derive the session keys for that past session.
*   **DH**: Ephemeral DH (DHE or ECDHE) **provides PFS**. Because the private keys used to compute the shared secret are generated uniquely for every session and immediately destroyed, compromising the server's long-term private key in the future yields no information about the ephemeral private keys used in past sessions.

### 3. Computational Asymmetry
*   **RSA**: Computationally lighter for the client but requires one asymmetric operation (decryption) on the server side.
*   **DH**: Requires computationally expensive asymmetric operations (e.g., modular exponentiation) on **both** the client and server sides to generate ephemeral keys and perform the key exchange calculation.

This covers the requirements. I will output this text.
Double check LaTeX/Unicode math allowance. I used minimal math, which is fine.

Final check of the prompt: "Write your complete answer to `/app/answers/A.2.md` in Markdown... Only this file is graded."
I will provide the text block.
Since I am an AI, I will just output the text. The system instruction says "Reply only with the exact content of the answer file".

Text:
The primary difference between RSA and Diffie-Hellman (DH) based key exchange mechanisms lies in the method of shared secret establishment and the resulting security property known as Perfect Forward Secrecy (PFS).

1. **Transport vs. Agreement Mechanism**:
   - **RSA** is a **key transport** mechanism. The client generates a random pre-master secret and encrypts it using the server’s long-term public key. The server decrypts it using its long-term private key. The server contributes no randomness to the key generation.
   - **DH** is a **key agreement** mechanism. Both parties generate temporary key pairs, exchange public keys, and independently compute the shared secret. The secret is derived locally on both sides and never transmitted.

2. **Perfect Forward Secrecy (PFS)**:
   - **RSA**: Static RSA key exchange **lacks PFS**. If an adversary captures the handshake and later compromises the server's long-term private key, they can decrypt the pre-master secret and recover the session keys for that recorded session.
   - **DH (Ephemeral/DHE)**: Ephemeral DH **provides PFS**. Because the private keys used to compute the shared secret are generated uniquely for each session and immediately discarded, compromising the long-term private key later reveals nothing about past session keys.

3. **Computational Overhead**:
   - **RSA**: Requires only one asymmetric operation (decryption) on the server side per handshake.
   - **DH**: Requires computationally expensive asymmetric operations (e.g., modular exponentiation) on **both** the client and server sides to generate ephemeral keys and compute the shared secret.

This is concise, rigorous, and accurate.
I will output this.
