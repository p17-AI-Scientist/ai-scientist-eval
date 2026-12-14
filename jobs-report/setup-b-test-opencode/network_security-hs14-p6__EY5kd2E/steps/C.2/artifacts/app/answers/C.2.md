# Certificate Signing Request – Keys Involved

A **Certificate Signing Request (CSR)** is the data structure a requester sends to a Certificate Authority (CA) in order to obtain an X.509 certificate.  The CSR is defined by PKCS#10 and consists of three logical parts:

1. **Subject information** – the distinguished name (DN) and optional extensions that identify the entity (e.g., common name, organization, subjectAltName).
2. **Public key** – the *public* component of the key pair the requester wishes the CA to certify.  The public key is encoded with its algorithm identifier (e.g., `rsaEncryption`, `id‑ecPublicKey` with curve parameters, or `ed25519`).
3. **Signature** – the CSR is signed with the *private* key that corresponds to the supplied public key.  The signature proves to the CA that the holder of the private key authorises the request.

### Which key(s) are *part* of the CSR?
- **Public key** – **Yes**.  The public key (and its algorithm identifier) is an explicit field inside the CSR and is what the CA will embed in the issued certificate.
- **Private key** – **No**.  The private key never leaves the requester’s environment.  It is only used locally to create the digital signature over the CSR; the CA never sees it.
- **Key pair** – The CSR indirectly references the private key via the signature, but the private component is *not* transmitted.

Therefore, the only key material that is part of the CSR sent to **CAsimple** is the *public key* (together with its algorithm ID).  The corresponding private key remains secret on the requester’s side and is used solely to sign the CSR.
