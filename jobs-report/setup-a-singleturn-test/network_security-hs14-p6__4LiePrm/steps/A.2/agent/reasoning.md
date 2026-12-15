The task: answer Question A.2: difference between RSA and DH based key exchange mechanisms in TLS. Provide brief explanation, rigorous reasoning. Output markdown file content. So we need to produce content for /app/answers/A.2.md.

We should write a concise answer (maybe a paragraph) explaining main difference: RSA key exchange uses static server certificate RSA key; client encrypts pre-master secret with server's public key, no forward secrecy because if server private key compromised past sessions decrypted; Diffie-Hellman (DHE/ECDHE) uses ephemeral DH parameters; both parties contribute to shared secret, private exponent generated per session, giving forward secrecy. Also RSA can be used for authentication only but not PFS; DH provides PFS; difference also in server having to sign DH parameters vs RSA encryption.

Let's write answer accordingly with rigorous reasoning.

Will produce markdown.

