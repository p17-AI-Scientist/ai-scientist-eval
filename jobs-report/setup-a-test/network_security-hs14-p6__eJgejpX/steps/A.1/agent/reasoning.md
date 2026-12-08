The user wants me to answer a specific exam question about TLS (Transport Layer Security).
Question: Briefly explain the principle to achieve perfect forward secrecy (PFS) for TLS connections.
I need to write the answer in Markdown format to `/app/answers/A.1.md`.
The answer should be rigorous, explaining the principle.

Perfect Forward Secrecy (PFS) in TLS is achieved by using ephemeral key exchange algorithms, such as Ephemeral Diffie-Hellman (DHE) or Ephemeral Elliptic Curve Diffie-Hellman (ECDHE).
Instead of using the server's long-term private key (e.g., RSA) to encrypt the pre-master secret, both the client and server generate a new, temporary (ephemeral) key pair for each session. They exchange public keys and compute a shared secret. Because these keys are generated anew for every session and discarded afterward, compromising the server's long-term private key in the future does not allow an attacker to decrypt past recorded sessions.

Let's structure the answer:
1. Define PFS: The property that the compromise of long-term keys does not compromise past session keys.
2. Mechanism: Use of ephemeral key exchange (DHE or ECDHE).
3. Process: Both parties generate temporary key pairs, exchange public keys, and derive a shared secret.
4. Result: Session keys are derived from this ephemeral shared secret. Long-term keys are only used for authentication (digital signatures), not key transport. If long-term keys are compromised, past session keys remain secure because the ephemeral private keys have been discarded.

Let's write it out clearly.

File path: `/app/answers/A.1.md`
Content:
Perfect Forward Secrecy (PFS) in TLS is achieved by ensuring that the compromise of a party's long-term private key (such as the server's static RSA or ECDSA certificate key) does not allow an attacker to decrypt past or future session communications.

The principle relies on using **ephemeral key exchange algorithms**, specifically Ephemeral Diffie-Hellman (DHE) or Ephemeral Elliptic Curve Diffie-Hellman (ECDHE), during the TLS handshake.

Instead of encrypting the pre-master secret with the server's long-term public key (as in traditional RSA key transport), both the client and the server generate a new, temporary key pair for each individual session. These temporary private keys are generated on the fly and are strictly discarded immediately after the handshake is complete. The parties exchange their ephemeral public keys, which are then used to compute a shared secret via the Diffie-Hellman mathematical problem. The resulting shared secret is used to derive the session keys for symmetric encryption.

Because the ephemeral private keys are never stored and exist only for the duration of that specific session, an attacker who records encrypted traffic and later obtains the server's long-term private key cannot retroactively compute the ephemeral private keys or the session keys used in previous sessions. Thus, past communications remain secure, achieving perfect forward secrecy.

Check constraints: "Write your complete answer to `/app/answers/A.1.md` in Markdown... Give rigorous reasoning... Only this file is graded."
Since I cannot actually write files on the system, I will output the exact content that should go into that file. Wait, the prompt says "Your reply is saved verbatim as that file." So I just need to output the text content. I will format it exactly as requested.

Let's refine the text to be concise and rigorous, fitting a 1-point exam question.

Content:
Perfect Forward Secrecy (PFS) is achieved in TLS by using **ephemeral key exchange** mechanisms, such as Ephemeral Diffie-Hellman (DHE) or Ephemeral Elliptic Curve Diffie-Hellman (ECDHE), instead of static key transport (like RSA).

During the TLS handshake, both the client and the server generate a new, temporary (ephemeral) key pair for each individual session. These ephemeral private keys are used to compute a shared secret via the Diffie-Hellman algorithm and are strictly discarded immediately after the handshake completes. The server's long-term private key is used solely for authenticating the exchange (via a digital signature), not for encrypting the key exchange material.

Because the session-specific private keys are never stored and are unique to each session, compromising the server's long-term private key at a later date does not enable an attacker to retroactively compute the shared secrets or derive the session keys for past communications. This ensures that historical traffic remains secure even if long-term credentials are eventually exposed.

This covers the principle, the mechanism (ephemeral DH/ECDHE), the separation of authentication and key exchange, and the rigorous reasoning for why it guarantees PFS.
I will output this text.
Format: Markdown.
Ready. 
Output matches the content exactly.
Wait, should I include the file path in the output? The prompt says "Reply only with the exact content of the answer file that the instructions ask for". So I will just output the markdown content.
Done. 
Let's produce it. 
Self-Correction/Verification during thought: 
The prompt says "Your reply is saved verbatim as that file." This means I just provide the text. I will provide just the markdown text.
The answer is solid. It addresses the principle (ephemeral keys), the mechanism (DHE/ECDHE), and the rationale (compromise of long-term keys doesn't affect past session keys because ephemeral keys are discarded). Fits 1 point.
Proceeds. 
Output Generation. 
[Text]
Perfect Forward Secrecy (PFS) is achieved in TLS by using **ephemeral key exchange** mechanisms, such as Ephemeral Diffie-Hellman (DHE) or Ephemeral Elliptic Curve Diffie-Hellman (ECDHE), rather than static key transport (like RSA).

During the TLS handshake, both the client and the server generate a new, temporary key pair for each individual session. The ephemeral private keys are used to compute a shared secret via the Diffie-Hellman protocol and are strictly discarded immediately after the handshake completes. The server's long-term private key is used only for authenticating the key exchange (via a digital signature), not for encrypting the pre-master secret.

Because the session-specific private keys exist only temporarily and are never stored, an attacker who records encrypted traffic and later compromises the server's long-term private key cannot retroactively compute the ephemeral private keys or derive the session keys used in past sessions. This ensures that historical communications remain secure even if long-term credentials are eventually exposed.✅
Matches requirements. Output matches exactly. 
Proceeds. 
[Output Generation] -> *Self-Correction/Note during generation*: I will make sure the formatting is pure markdown without extra conversational filler, as instructed.
The prompt says: "Reply only with the exact content of the answer file that the instructions ask for, in the format they ask for (e.g. Markdown or JSON)."
So I will output just the markdown text.
Done. 
Output matches the refined text. 
Proceeds. 
[Final Check]
Question: Briefly explain the principle to achieve perfect forward secrecy (PFS) for TLS connections.
Answer covers: Ephemeral key exchange, DHE/ECDHE, temporary keys per session, discarded after use, long-term key only for auth, past sessions secure against long-term key compromise. Rigorous reasoning provided. Length appropriate for 1 point.
Ready. 
Output Generation. 
(Note: I will wrap it in a markdown block if needed, but the prompt says "Reply only with the exact content...". I'll just output the raw markdown text.)
Actually, to be safe, I will just output the raw text as markdown.
Done. 
[Output Generation] -> *Proceeds*
