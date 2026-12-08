# Question D: Dangers of EXPORT Cipher Suites

EXPORT cipher suites were deliberately weakened to comply with historical cryptographic export regulations. They should be regarded as insecure by design. For example, `TLS_RSA_EXPORT_WITH_RC4_40_MD5` combines:

- `RSA_EXPORT` key exchange, which permits an export-grade RSA key,
- `RC4_40` record encryption, i.e. RC4 with a 40-bit key,
- `MD5` for message authentication.

Each of these components, and especially their combination, creates serious vulnerabilities.

## Weak 40-bit symmetric encryption

A 40-bit RC4 key has only \(2^{40}\) possible values, which is far too small for security. An attacker who records the encrypted traffic can brute-force the key with feasible resources, especially given known plaintext structure in TLS records. RC4 itself also has known statistical biases and keystream weaknesses, so even non-export RC4 is deprecated. With a 40-bit key, confidentiality is effectively broken: a passive eavesdropper can recover plaintext.

## Weak export-grade RSA key exchange

In export RSA key exchange, the server may use a temporary RSA key of about 512 bits, signed by its long-term certificate key, or may use an export-grade certificate key. A 512-bit RSA modulus is factorable with modern computing resources. If an attacker factors the export RSA key, then for a captured connection it can decrypt the RSA-encrypted premaster secret in the `ClientKeyExchange`, derive the master secret, and hence derive the TLS record keys.

This breaks both confidentiality and integrity for that connection: the attacker can decrypt traffic and can also forge or modify records because it knows the traffic keys. It also enables an active man-in-the-middle attack. The attacker can force negotiation of an export RSA suite, factor the temporary export key, recover the session keys, and then bridge any transcript differences by computing valid `Finished` messages. This is the basis of the FREAK attack. If the server’s long-term certificate key is itself export-grade and factorable, the attacker can even impersonate the server directly.

## Weak Diffie–Hellman export parameters

Analogous dangers exist for export-grade Diffie–Hellman suites. They use very small groups, historically around 512 bits. Such groups are vulnerable to discrete-logarithm precomputation and attacks, enabling passive decryption of recorded sessions and active downgrade attacks. This is the basis of the Logjam attack. In general, export-grade key exchange parameters provide insufficient security margins and may allow an attacker to recover the shared secret.

## Weak hash/MAC algorithm

The example suite uses MD5. MD5’s collision resistance is broken, and it is no longer considered an acceptable cryptographic hash. While HMAC-MD5 is not broken in the same way as plain MD5 collision resistance, using it in a deliberately weakened suite provides no meaningful security margin and is inconsistent with modern security requirements. The suite should not be used.

## Downgrade attacks

Because clients and servers may support both strong and export cipher suites, an active attacker can attempt to force the connection to use an export suite by manipulating the handshake, for example by altering the offered cipher-suite list. The danger is especially severe if an implementation incorrectly accepts an export suite that the client did not offer. In the presence of export-grade RSA or DH, the attacker can often recover the session keys and thus complete a full man-in-the-middle attack. Even when the protocol’s transcript authentication would normally detect handshake modification, a break of the export key exchange can allow the attacker to compute the necessary `Finished` messages and bridge the two handshake transcripts.

## Consequences for TLS security goals

EXPORT cipher suites undermine the core TLS goals:

- **Confidentiality:** 40-bit RC4 and 512-bit RSA/DH make key recovery or brute force feasible.
- **Integrity:** once the attacker recovers the session keys, it can forge or modify records.
- **Authentication against active attackers:** an active man-in-the-middle can downgrade to export suites and then read or modify traffic, even if the server’s long-term certificate is otherwise valid.
- **Security margins and agility:** export suites are obsolete, violate modern policy, and provide no safe deployment scenario.

In summary, EXPORT cipher suites are dangerous because they use deliberately weak key sizes and algorithms, enabling brute-force attacks, factoring of export RSA keys, attacks on small Diffie–Hellman groups, and downgrade-based man-in-the-middle attacks. They should be disabled entirely.
