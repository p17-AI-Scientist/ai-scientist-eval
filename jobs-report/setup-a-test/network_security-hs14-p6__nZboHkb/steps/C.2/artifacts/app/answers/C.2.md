A certificate signing request (CSR, typically PKCS#10) contains the requester’s **public key** together with the subject metadata (e.g., common name, organization) and requested extensions. It does **not** contain the corresponding **private key**. The private key remains secret with the requester.

The CSR is self-signed: the requester uses the private key to sign the CSR, and the CA verifies that signature using the public key included in the CSR. This proves possession of the private key corresponding to the requested public key, preventing someone from requesting a certificate for a key they do not control. The CA then issues a certificate that binds the subject identity to that same public key and is signed by the CA’s signing key.

So, in terms of key types: the CSR carries the requester’s **public key** and a **signature made with the requester’s private key**; the private key itself is not part of the CSR and must never be sent to the CA.
