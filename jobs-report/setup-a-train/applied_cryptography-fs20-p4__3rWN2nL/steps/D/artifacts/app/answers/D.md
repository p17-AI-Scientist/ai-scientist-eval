# Question D — Dangers of EXPORT Cipher Suites

EXPORT cipher suites such as `TLS_RSA_EXPORT_WITH_RC4_40_MD5` were designed to comply with historical U.S. export restrictions. They deliberately use weakened cryptographic parameters. Their presence in a TLS implementation is dangerous for several reasons.

## 1. Deliberately weak symmetric keys

Suites like `..._WITH_RC4_40_...` or `..._WITH_DES40_...` use only **40-bit symmetric keys**. A 40-bit key space has size

\[
2^{40} \approx 1.1 \times 10^{12},
\]

which is far below any modern security level. Brute-force search over such a key space is feasible with ordinary hardware, and specialized or parallel hardware makes it even easier. Once the traffic key is recovered, the attacker can decrypt and, depending on the mode, forge protected records. The suite name `RC4_40_MD5` also indicates the use of RC4 and HMAC-MD5, both of which are deprecated and weak by modern standards; the 40-bit key is the most immediate break.

## 2. Weak export-grade public-key parameters

EXPORT suites also weaken the key exchange itself.

- **`RSA_EXPORT`**: the server may use a temporary RSA key of only about 512 bits for encrypting the premaster secret, even if its long-term certificate key is stronger. A 512-bit RSA modulus is factorable with modern resources. Once the attacker factors the temporary RSA modulus, they recover the encrypted premaster secret, derive the master secret via the TLS PRF, and thus obtain the session keys. This is essentially the **FREAK** attack.

- **`DHE_EXPORT`**: the Diffie–Hellman group is limited to about 512 bits. Discrete logarithms in such groups are feasible, and for commonly used export DH primes precomputation can make breaking individual connections even cheaper. This is essentially the **Logjam** attack.

In both cases, the server’s signature over the ephemeral key may still be valid and may authenticate the server, but the key exchange itself is broken. Authentication of the server does not protect confidentiality if the negotiated key exchange can be solved by the attacker.

## 3. Downgrade attacks

A particularly serious danger is that EXPORT suites enable **downgrade attacks**. During the TLS handshake, the client’s cipher-suite list in `ClientHello` is sent before the handshake is authenticated. A man-in-the-middle can modify the `ClientHello` to remove all strong cipher suites and leave only EXPORT suites. If the server supports an EXPORT suite, it will select one. The handshake transcript will then contain the modified messages, so the eventual `Finished` MACs are consistent with the downgraded handshake; neither party necessarily detects the modification.

Thus, merely **supporting** an EXPORT suite can be dangerous even if the client and server would normally prefer strong cryptography. An active attacker can force the connection down to the weak suite and then break it using the weaknesses above. This is the core of the FREAK and Logjam attacks.

## 4. Violation of TLS security goals

Because the session keys or key-exchange secrets can be recovered, EXPORT suites undermine:

- **Confidentiality**: the attacker can decrypt application data.
- **Integrity**: with the session keys, the attacker can forge or modify protected records.
- **Effective authentication of the channel**: the server may be authenticated, but the resulting channel is not secure against an active attacker who can break the export key exchange.

They may also weaken **forward secrecy** depending on the key-exchange variant, and they lower the overall security floor of any deployment that enables them.

## 5. Obsolete and dangerous by design

EXPORT suites were a political/regulatory compromise, not a cryptographic design goal. Modern TLS versions and current security guidance remove or prohibit them. TLS 1.3 does not include EXPORT cipher suites at all. The correct defense is to disable all EXPORT suites on both clients and servers; supporting them creates an unnecessary attack surface and enables downgrade-based key recovery attacks.
