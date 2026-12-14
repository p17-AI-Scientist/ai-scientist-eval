# Certificate Pinning

Certificate pinning is a client‑side security technique that restricts which TLS server certificates (or public keys) are considered valid for a given hostname, independent of the normal Certificate Authority (CA) trust chain.

### Core idea
1. **Pre‑define trusted material** – The application (or browser) is shipped with a *pin* – typically the exact DER‑encoded certificate, a hash of the certificate, or the hash of the public key (SPKI).  This is stored locally and associated with the target domain (e.g., `example.com`).
2. **During the TLS handshake** – After the server presents its certificate chain, the client validates the chain as usual **and** checks that the presented leaf certificate (or one of its intermediate certificates) matches the pinned material.
3. **Decision** – If the presented certificate matches the pin, the connection is accepted; otherwise the client aborts the handshake, even if the certificate is otherwise valid and signed by a trusted CA.

### Why it improves security
* **Mitigates CA compromise** – An attacker who obtains a malicious certificate from a compromised or rogue CA cannot impersonate the pinned domain because the certificate will not match the stored pin.
* **Limits trust to a known key** – The client trusts only the explicitly pinned key, reducing the attack surface of the expansive public‑root PKI.
* **Detects unexpected certificate changes** – Legitimate certificate rotation must be coordinated with the client (e.g., updating the pin in the application), which makes sudden changes a signal of potential compromise.

### Common forms
* **Static pinning** – The pin is hard‑coded in the application binary or configuration file.
* **Dynamic pinning (HPKP, now deprecated)** – The server instructs the client via an HTTP header which pins to store for future connections.

In summary, certificate pinning ties a service to a specific certificate or public key, and the client rejects any TLS connection that does not present the exact pinned material, thereby providing protection against fraudulent certificates issued by otherwise trusted CAs.
