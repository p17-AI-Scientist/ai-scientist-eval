# Certificate Pinning

**Definition** – Certificate pinning is a client‑side security technique that restricts which X.509 certificate (or public‑key) a client will accept for a given TLS server, overriding the normal PKIX validation that trusts any certificate signed by a trusted CA chain.

---

### How it works
1. **Selection of a trusted certificate** – The application embeds ("pins") a specific certificate fingerprint, the full DER‑encoded certificate, or the public‑key hash of the server it expects to talk to. This value is stored locally (hard‑coded, configuration file, or secure storage).
2. **TLS handshake** – When the client connects, the server presents its certificate chain as usual.
3. **Pin verification** – After the standard CA verification succeeds, the client extracts the relevant data (e.g., the leaf certificate’s public‑key hash) and compares it against the pinned value.
   * If the values match, the handshake proceeds and the connection is considered authentic.
   * If they differ, the client aborts the connection, even if the certificate is otherwise valid and signed by a trusted CA.

---

### Rationale
* **Mitigate CA compromise** – An attacker who obtains a fraudulent certificate from a compromised or malicious CA would normally be trusted by the PKI. Pinning eliminates this attack surface because the client only trusts the specific pinned certificate/public‑key.
* **Prevent Man‑in‑the‑Middle (MitM)** – An adversary controlling a network can present a valid‑looking certificate from another CA; pinning blocks such MitM attacks.
* **Reduce reliance on the global trust store** – Especially useful for mobile or embedded applications that cannot update their CA bundle frequently.

---

### Practical considerations
* **Key rotation** – Because pins are static, the server must retain the same public key (or provide a secondary pin) across certificate renewals; otherwise legitimate updates will break the client.
* **Pinning scope** – Pins may be scoped to a hostname, a set of hostnames, or even a public‑key algorithm, depending on the implementation.
* **Backup pins** – Many implementations include a “backup” pin to allow a smooth transition to a new certificate while maintaining protection.

---

### Summary
Certificate pinning enhances TLS security by binding a client to a particular server certificate (or its public key) and rejecting any other certificate, even if it is otherwise valid under the PKI. This mitigates attacks that exploit compromised CAs or forged certificates, at the cost of requiring careful key management and rotation strategies.
