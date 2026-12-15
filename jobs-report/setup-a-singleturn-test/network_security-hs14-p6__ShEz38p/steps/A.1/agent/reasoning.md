The user wants me to answer an exam question about TLS.
The topic is "Perfect Forward Secrecy (PFS)".
Question A.1 asks to briefly explain the principle to achieve perfect forward secrecy for TLS connections.
I need to write the answer to `/app/answers/A.1.md` in Markdown.

Wait, I cannot write files or run tools. The prompt says "You cannot run tools, execute code, or write files. Reply only with the exact content of the answer file that the instructions ask for, in the format they ask for".
So I should just output the content that would go into the file.

Let's recall the principle of Perfect Forward Secrecy (PFS) in TLS.
In standard TLS without PFS, the session keys are derived from the server's long-term private key (e.g., using RSA for key exchange). If the server's long-term private key is compromised later, an attacker can decrypt all past recorded TLS sessions.
To achieve PFS, each TLS session must use ephemeral (temporary) keys for key exchange. This means the keys used to encrypt the session traffic are generated uniquely for that specific session and are not derived from the long-term private key.
Common mechanisms to achieve this in TLS are ephemeral Diffie-Hellman (DHE) or Elliptic Curve Diffie-Hellman (ECDHE).
In ECDHE, the server sends a certificate containing its long-term public key (for authentication), but the key exchange uses a temporary (ephemeral) EC key pair. The shared secret is computed using the ephemeral keys, so compromising the long-term private key does not reveal the ephemeral private keys or the shared secrets of past sessions.

Let's structure the answer:
1. Definition/Goal of PFS: Ensures that compromise of long-term private keys does not compromise past session keys.
2. Mechanism: Use of ephemeral (temporary) key pairs for each session during the key exchange phase.
3. How it works in TLS: Instead of the server's long-term private key directly encrypting the premaster secret (as in static RSA key exchange), TLS uses ephemeral Diffie-Hellman (DHE) or Elliptic Curve Diffie-Hellman (ECDHE).
4. Result: The session keys are derived from these ephemeral keys. Once the session ends, the ephemeral keys are discarded. Even if the server's long-term private key is stolen later, the attacker cannot retroactively compute the session keys for past connections.

Let's refine the answer to be rigorous and concise, fitting for a 1-point exam question.

Draft:
Perfect Forward Secrecy (PFS) ensures that the compromise of a server's long-term private key does not allow an attacker to decrypt past TLS session traffic. The principle to achieve PFS is to use **ephemeral (temporary) key pairs** for the key exchange mechanism in each TLS session, rather than deriving session keys directly from the server's long-term private key.

Specifically, instead of using static RSA key exchange, TLS employs ephemeral Diffie-Hellman (DHE) or Ephemeral Elliptic Curve Diffie-Hellman (ECDHE). During the handshake, both parties generate temporary public/private key pairs. The shared secret is derived from these ephemeral keys, and the server's long-term private key is used solely for digital signatures to authenticate the key exchange (e.g., signing the ephemeral public keys). Because the ephemeral private keys are generated fresh for every session and securely discarded immediately after the session ends, a future compromise of the long-term private key cannot be used to retroactively compute past session keys.

This looks solid. It covers the goal, the specific technique (ephemeral DH/ECDHE), the role of the long-term key (authentication only), and the security guarantee (keys are discarded and session keys aren't derivable from long-term keys).

Format: Markdown.
File: `/app/answers/A.1.md`

Let's output exactly the content.
Wait, I will just provide the markdown text directly.
Checking constraints: "Reply only with the exact content of the answer file that the instructions ask for, in the format they ask for"

Content:
Perfect Forward Secrecy (PFS) ensures that the compromise of a server's long-term private key does not compromise the confidentiality of past TLS sessions. The principle to achieve PFS is to use **ephemeral (temporary) key pairs** for the key exchange in every session, ensuring that session keys are not derived directly from the server's long-term private key.

In practice, this is implemented using Ephemeral Diffie-Hellman (DHE) or Ephemeral Elliptic Curve Diffie-Hellman (ECDHE). During the TLS handshake:
1. Both the client and server generate a temporary public/private key pair.
2. They exchange these ephemeral public keys to compute a shared secret, which is then used to derive the symmetric session keys.
3. The server's long-term private key is used only to digitally sign its ephemeral public key (and sometimes the client's), providing authentication without directly participating in the key derivation.
4. Once the session concludes, the ephemeral private keys are securely destroyed.

Because the shared secret depends on these short-lived keys, even if an attacker obtains the server's long-term private key in the future, they cannot retroactively compute the session keys or decrypt past recorded traffic.
