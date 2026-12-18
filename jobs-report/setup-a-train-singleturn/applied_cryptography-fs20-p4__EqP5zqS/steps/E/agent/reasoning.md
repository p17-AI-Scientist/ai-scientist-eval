We need to write answer in Markdown for question E (4 points). Provide explanation why overhaul needed, main enhancements of TLS 1.3 compared to earlier versions. Provide rigorous reasoning.

Let's craft a concise but thorough answer. Use headings maybe. Provide points: security deficiencies (complex handshake, legacy features, lack of forward secrecy, downgrade attacks, 0-RTT, etc.), performance issues (multiple round trips), cryptographic agility, removal of insecure algorithms, simplify state machine, improve confidentiality and integrity, reduce handshake latency.

Main enhancements: handshake reduced to 1-RTT (or 0-RTT), mandatory forward secrecy, removal of RSA key transport and static Diffie-Hellman, removal of MD5/SHA-1, removal of CBC mode ciphers, use of AEAD only (AES-GCM, ChaCha20-Poly1305), 0-RTT data with replay protections, simplified cipher suite negotiation, removal of export suites, removal of renegotiation, improved record layer (encrypted header bits), key schedule using HKDF, early data, post-handshake authentication, tighter transcript binding, etc.

Will include rationale with references.

Write in Markdown.

