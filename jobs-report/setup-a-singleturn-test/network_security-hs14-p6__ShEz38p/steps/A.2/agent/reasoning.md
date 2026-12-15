The user wants me to answer Question A.2 from a university "Network Security" exam.
The question asks to briefly explain the main difference between the RSA and the DH (Diffie-Hellman) based key exchange mechanisms.
I need to write the answer in Markdown format and save it to `/app/answers/A.2.md`. Wait, the instructions say "Reply only with the exact content of the answer file that the instructions ask for, in the format they ask for... Your reply is saved verbatim as that file." So I will just output the Markdown text.

Key points to cover for RSA vs DH key exchange in TLS:
- RSA key exchange: The client generates a pre-master secret, encrypts it with the server's public key (from its certificate), and sends it to the server. The server decrypts it with its private key. The key is static for the session, and if the server's long-term private key is compromised in the future, past sessions can be decrypted (no Perfect Forward Secrecy).
- DH (Diffie-Hellman) key exchange: Both client and server contribute to generating the shared secret using ephemeral keys (usually ephemeral DH, or ECDHE). The shared secret is generated on the fly and not transmitted over the network. If the server's long-term private key is compromised, past sessions cannot be decrypted because the ephemeral private keys are discarded (provides Perfect Forward Secrecy).
- Main difference: RSA relies on the server's long-term private key for decryption of the pre-master secret, while DH relies on a shared computation between client and server using ephemeral keys. This leads to the difference in Forward Secrecy.

Let's formulate a rigorous but brief explanation suitable for a 1-point exam question.

Draft:
The main difference lies in how the pre-master secret is established and the resulting forward secrecy properties:
1. **RSA Key Exchange**: The client generates a random pre-master secret, encrypts it with the server's public key (from its certificate), and transmits it to the server. The server decrypts it using its long-term private key. Since the secret is encrypted and sent over the network, the security of past sessions depends on the confidentiality of the server's long-term private key. If this key is compromised later, all previously recorded encrypted sessions can be decrypted (lacks Perfect Forward Secrecy).
2. **DH (Diffie-Hellman) Key Exchange**: Both the client and server generate ephemeral key pairs and exchange their public components. The shared secret (pre-master secret) is computed locally by both parties using their own ephemeral private key and the other party's ephemeral public key. The secret is never transmitted over the network. Because ephemeral keys are generated for each session and discarded afterward, compromising the server's long-term private key does not allow an attacker to decrypt past sessions (provides Perfect Forward Secrecy).

In summary, RSA transmits an encrypted shared secret dependent on a long-term key, whereas DH computes a shared secret locally using ephemeral keys, enabling Perfect Forward Secrecy.

Check constraints: "Briefly explain the main difference", "rigorous reasoning", "Markdown".
The draft looks solid. I will format it clearly.
I will output exactly the markdown content.
No extra text.
Let's refine it slightly to be concise and exam-appropriate.

"The main difference is whether the shared secret is transmitted and whether the mechanism supports Perfect Forward Secrecy (PFS):

- **RSA Key Exchange**: The client generates a pre-master secret, encrypts it with the server's public key, and sends it to the server. The server decrypts it using its long-term private key. The security of past sessions relies on the secrecy of this long-term private key. If the private key is compromised in the future, an attacker can decrypt all previously recorded sessions (no PFS).

- **DH (Diffie-Hellman) Key Exchange**: Both parties generate ephemeral key pairs and exchange public components. The shared secret is computed locally by both sides and is never transmitted over the network. Since ephemeral keys are used for each session and discarded afterward, the compromise of the server's long-term private key does not allow decryption of past sessions. Thus, DH provides Perfect Forward Secrecy.

In short, RSA transmits a static, long-term-key-dependent secret, while DH computes a session-specific secret locally using ephemeral keys, thereby achieving PFS."

This covers the operational difference and the security difference (PFS), which is the core of the "main difference" in the context of the previous question (A.1 asked about PFS). It's rigorous and fits a 1-point question.
Ready. Output matches exactly.✅
I will produce the markdown text now. 
Wait, the prompt says "Write your complete answer to `/app/answers/A.2.md`... Your reply is saved verbatim as that file."
So I will just output the markdown content. No code blocks needed unless requested, but standard markdown is fine. I'll just output the raw text.
Actually, to be safe, I'll just output the raw markdown text directly.
Let's verify everything.
Question: Briefly explain the main difference between the RSA and the DH based key exchange mechanisms.
Answer covers: transmission vs local computation, dependence on long-term vs ephemeral keys, PFS vs no PFS.
Matches network security curriculum.
Proceeds. 
Output matches the draft.✅
Done. 
Generating response. 
[Self-Correction/Verification during thought]
Is there anything else? The prompt says "Only this file is graded." and "Reply only with the exact content of the answer file". I will provide just the markdown text.
I will structure it clearly.
All good. 
Output matches response. 
Proceeds. 
[Output Generation] -> *Self-Correction/Refinement during generation prep*: I should make sure it's strictly Markdown. I'll use bullet points for readability.
"The main difference lies in how the shared secret (pre-master secret) is derived and whether the mechanism supports Perfect Forward Secrecy (PFS):

- **RSA Key Exchange**: The client generates a random pre-master secret, encrypts it with the server's public key, and transmits it to the server. The server decrypts it using its long-term private key. Because the secret is encrypted and sent over the network, the confidentiality of past sessions depends entirely on the secrecy of the server's long-term private key. If this key is compromised in the future, an attacker can decrypt all previously recorded sessions. Thus, RSA lacks Perfect Forward Secrecy.

- **DH (Diffie-Hellman) Key Exchange**: Both the client and server generate ephemeral key pairs and exchange their public components. The shared secret is computed locally by both parties using their own ephemeral private key and the other party's ephemeral public key. The secret is never transmitted over the network. Since ephemeral keys are generated per session and discarded immediately after use, compromising the server's long-term private key does not allow decryption of past sessions. Therefore, DH (specifically Ephemeral DH or ECDHE) provides Perfect Forward Secrecy.

In summary, RSA relies on transmitting a long-term-key-protected secret, while DH computes a session-specific secret locally using ephemeral keys, fundamentally differing in their forward secrecy guarantees and exposure of the pre-master secret."
This is perfect. I will output this exactly. 
Proceeds. 
[Final Check] The prompt says "Write your complete answer to `/app/answers/A.2.md` in Markdown". I will just output the markdown content. No extra words.
Done. 
Output Generation. 
[Output] -> *Proceeds*
