# Dangers of EXPORT Cipher Suites in Pre-TLS 1.3

## What EXPORT suites are

Export cipher suites such as `TLS_RSA_EXPORT_WITH_RC4_40_MD5` were designed in the 1990s to comply with cryptographic export regulations. They deliberately use weakened algorithms or parameters:

- export-grade RSA key exchange, typically with a 512-bit RSA modulus;
- export-grade Diffie–Hellman with a small group, typically around 512 bits;
- 40-bit symmetric keys, e.g. RC4 with a 40-bit key or single-DES;
- older hash/MAC algorithms such as MD5.

Thus the suite name above means export RSA key exchange, 40-bit RC4 for bulk encryption, and MD5-based MAC.

## Main dangers

### 1. Weak confidentiality

The cryptographic parameters are small enough to be broken by feasible attacks:

- A 40-bit symmetric key has only \(2^{40}\) possibilities, which is easily searched by exhaustive key search with modern hardware or cloud resources.
- A 512-bit RSA modulus can be factored. Once factored, the attacker recovers the RSA-encrypted premaster secret and can derive the traffic keys.
- A 512-bit Diffie–Hellman group is small enough for discrete-logarithm attacks, especially with precomputation as in the Logjam attack.

Consequently, an adversary who records a connection using an EXPORT suite can later recover the session keys and decrypt the traffic. For RSA key transport, this also defeats any apparent forward secrecy: the short temporary RSA key can be factored from the recorded handshake.

### 2. Integrity and authentication failures

Once the traffic keys are recovered, the attacker can also derive the MAC keys. Therefore the attacker is not limited to eavesdropping: it can forge or modify records so that they are accepted as authentic. TLS integrity protection collapses together with confidentiality when the session keys are recovered.

### 3. Downgrade attacks

EXPORT suites enable active downgrade attacks. A man-in-the-middle can modify the client’s `ClientHello` to include an export suite or to remove stronger suites, causing the server to select an export suite. The resulting handshake can still be cryptographically “valid” from the client’s perspective: the server signs its handshake, and the `Finished` messages authenticate the transcript. But the authenticated transcript now uses deliberately weak cryptography. The attacker does not need to break the server’s certificate or signature; it only needs to force selection of a weak suite.

This is the basis of attacks such as:

- **FREAK**, which exploits export RSA key exchange by factoring the 512-bit RSA key;
- **Logjam**, which exploits export Diffie–Hellman by attacking the small group.

### 4. Vulnerable fallback and legacy support

Even if a client and server normally use strong cipher suites, supporting an EXPORT suite means an attacker can target the weakest accepted configuration. The security of the connection is therefore bounded by the weakest suite that either endpoint is willing to negotiate. This is especially dangerous because export suites were often retained for compatibility long after they were cryptographically obsolete.

### 5. Weak primitives beyond key size

In `TLS_RSA_EXPORT_WITH_RC4_40_MD5`, RC4 itself has known statistical biases, and 40-bit RC4 is far below any acceptable security level. MD5 is also deprecated. While HMAC-MD5 is not broken in the same way as MD5 collision resistance, relying on it is still poor cryptographic hygiene and is unnecessary in modern TLS.

## Conclusion

EXPORT cipher suites are dangerous because they deliberately provide only export-grade security: 40-bit symmetric keys and 512-bit RSA/DH parameters are breakable. This allows passive decryption of recorded traffic and, after key recovery, forgery of protected records. They also enable active downgrade attacks such as FREAK and Logjam, in which an attacker forces an authenticated but weak handshake. For these reasons, EXPORT suites are obsolete and are prohibited in TLS 1.3.
