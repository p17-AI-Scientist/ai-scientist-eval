# Problem 4 – Question A

**What are the main security goals of the TLS protocol?**

---

Transport Layer Security (TLS) is designed to provide a set of *confidentiality, integrity, and authentication* guarantees for data exchanged between a client and a server (or between any two communicating peers).  In an academic setting the “main security goals” are usually enumerated as follows, each accompanied by a brief justification rooted in the threat model of TLS.

1. **Confidentiality (Privacy of the Application Data)**
   *Goal:* Prevent an eavesdropper who can observe the network traffic from learning any information about the exchanged application‑layer messages.
   *Reasoning:* TLS achieves confidentiality by establishing a shared secret (the *master secret*) after a handshake based on public‑key or (in newer versions) pre‑shared key mechanisms.  The secret is then used to derive symmetric encryption keys for record protection.  Even if the adversary records the entire session, the ciphertext alone does not reveal the plaintext without knowledge of the session keys, assuming the underlying symmetric cipher is IND‑CPA secure.

2. **Integrity (Data‑Origin Authentication and Protection Against Modification)**
   *Goal:* Ensure that any record received by a peer is exactly the one that was sent by the other peer, i.e., it has not been altered, truncated, reordered, or injected.
   *Reasoning:* Each TLS record is accompanied by a MAC (Message Authentication Code) or, in AEAD constructions (e.g., AES‑GCM, ChaCha20‑Poly1305), an authenticated‑encryption tag.  The MAC/tag is computed over both the ciphertext (or plaintext in the case of encrypt‑then‑MAC) and a sequence number, which prevents replay and reordering attacks.  If an attacker modifies any bit, verification will fail and the connection is terminated.

3. **Authentication of the Parties**
   *Goal:* Bind the cryptographic keys to the identities of the communicating endpoints, so that a client can be sure it is talking to the intended server (and, optionally, the server can be sure about the client).
   *Reasoning:* During the handshake the server presents a certificate signed by a trusted Certificate Authority (CA).  The client validates the certificate chain and the server’s public key, thereby authenticating the server’s identity.  Optional client authentication (client certificates or TLS‑PSK) can provide mutual authentication.  This step thwarts man‑in‑the‑middle (MitM) attacks, because a MitM cannot present a valid certificate for the target domain without possessing the corresponding private key.

4. **Forward Secrecy (Key‑Compromise Impersonation Resistance)**
   *Goal:* Guarantee that compromise of long‑term private keys does **not** retroactively expose past session keys.
   *Reasoning:* Modern TLS versions encourage (and often require) *ephemeral* Diffie‑Hellman key exchange (DHE or ECDHE).  The resulting shared secret depends on an ephemeral private exponent that is discarded after the handshake, so even if an adversary later learns the server’s static private key, they cannot reconstruct past master secrets.

5. **Replay Protection**
   *Goal:* Prevent an attacker from capturing a legitimate TLS record and replaying it later to cause unintended actions.
   *Reasoning:* The sequence number incorporated into the MAC/tag is never reused; a receiver will reject any record whose sequence number is out of order or already seen.  Thus a captured record cannot be replayed without detection.

6. **Denial‑of‑Service Mitigation (Limited Resource Commitment)**
   *Goal:* Limit the amount of computational effort a server must invest before it can ascertain that a client possesses the correct cryptographic material.
   *Reasoning:* TLS uses a *stateless* cookie exchange (in DTLS) or *early data* (TLS 1.3) that allows the server to defer expensive private‑key operations until after a client proves possession of the handshake secret.  While not a primary confidentiality/integrity goal, it is a security‑related design objective that reduces the impact of DoS attacks.

---

### Summary
The TLS protocol’s principal security goals are to provide **confidentiality**, **integrity**, and **authentication** of the communicating parties, while additionally guaranteeing **forward secrecy**, **replay protection**, and **limited exposure to DoS attacks**.  Each goal directly addresses a class of attacks (eavesdropping, tampering, impersonation, key compromise, replay, and resource‑exhaustion) that are realistic in the Internet threat model, thereby establishing a trustworthy channel for arbitrary application‑layer protocols.
