# Question C: Cipher Suite Negotiation in TLS

## What the feature accomplishes

Cipher suite negotiation allows the client and server to agree on a common set of cryptographic algorithms and parameters for a TLS connection. Rather than hard-coding a single algorithm suite, the client advertises the cipher suites it supports and the server selects one that it also supports and considers acceptable. The negotiated suite determines, depending on TLS version, algorithms such as:

- the key exchange or key establishment method and its parameters,
- the server authentication and signature algorithm,
- the record-layer encryption algorithm,
- the integrity/MAC algorithm or AEAD construction,
- the hash function used for key derivation and handshake transcript authentication.

In TLS 1.2, a cipher suite name typically specifies a key exchange/authentication family, a bulk encryption algorithm, a MAC algorithm, and a pseudorandom function (PRF) hash. In TLS 1.3, cipher suites specify only the AEAD record protection algorithm and the HKDF hash; key exchange groups and signature algorithms are negotiated separately via extensions.

## Why it is important

Cipher suite negotiation is important for several reasons:

1. **Interoperability:** Different clients and servers may support different algorithms. Negotiation lets them find a mutually supported configuration without requiring all implementations to support exactly one suite.

2. **Security agility:** Cryptographic algorithms age. Negotiation permits deployment of stronger algorithms while retaining compatibility with older peers, and permits phasing out weak algorithms. It also allows policy choices, such as disabling obsolete cipher suites.

3. **Separation of policy from mechanism:** The server can select a suite according to its security policy, while the client expresses its capabilities. This supports diverse hardware, performance requirements, and regulatory constraints.

4. **Protection against forced weak algorithms:** Because the server must choose from the client’s offered list and the handshake transcript is authenticated, an active attacker cannot simply substitute an arbitrary weak suite without detection. TLS also includes version-downgrade protections and `Finished` message authentication over the transcript.

## Mechanism in TLS

At a high level, negotiation proceeds as follows:

1. **Client offer:** The client sends a `ClientHello` containing a list of supported cipher suites, ordered according to client preference. It also includes supported TLS versions and relevant extensions, such as supported groups for key exchange and signature algorithms in TLS 1.3.

2. **Server selection:** The server examines the client’s list and selects one cipher suite that it supports and that satisfies its policy. It sends the choice in a `ServerHello`. In TLS 1.2, the selected cipher suite is in the `ServerHello`; in TLS 1.3, the cipher suite in `ServerHello` identifies the AEAD and HKDF hash, while the key exchange group and signature algorithm are selected through their respective extensions.

3. **Intersection requirement:** The selected suite must be one offered by the client. If the server cannot find an acceptable common suite, it terminates the handshake with an alert, such as `handshake_failure` (or an appropriate version-related alert in TLS 1.3).

4. **Binding to the handshake:** The negotiation is part of the handshake transcript. The `Finished` messages authenticate the transcript, so changes to the offered or selected parameters by an active attacker are detected. In TLS 1.3, additional downgrade protections are provided by version negotiation and the transcript-based key schedule.

Thus, cipher suite negotiation provides a flexible, policy-driven way for TLS peers to agree on cryptographic algorithms while preserving interoperability and allowing the protocol to evolve securely.
