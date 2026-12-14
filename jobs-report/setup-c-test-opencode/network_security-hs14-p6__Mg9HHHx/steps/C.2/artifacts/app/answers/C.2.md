# Keys in a Certificate Signing Request (CSR)

When you request a certificate from a CA (e.g., **CAsimple**), you generate a **Certificate Signing Request (CSR)**.  The CSR is an ASN.1‑encoded `PKCS#10` structure that contains:

1. **Subject Distinguished Name (DN)** – your organization name, common name, etc.
2. **Public key** – the *public part* of the key pair you intend to use for the certificate.  The key can be of any supported type (e.g., RSA, ECDSA, Ed25519).  The CSR records the algorithm identifier (e.g., `rsaEncryption`, `id-ecPublicKey`) and the public key material.
3. **Attributes (optional)** – extensions or extra data such as a challenge password or a CSR‑specific extension.
4. **Signature** – the CSR is signed with the *private* key that matches the public key in (2).  The signature proves possession of the private key but the private key itself is **not** transmitted.

### Therefore, the *type(s) of key* that appear **inside** the CSR are:
* **The public key** (and its algorithm identifier).  This can be RSA, an elliptic‑curve key (e.g., P‑256, P‑384), or an EdDSA key, depending on what you generated.
* **A proof‑of‑possession signature** created with the matching **private key** – the private key is not included, only its use for signing.

In summary, a CSR carries the **public key** (with its algorithm) and a **signature generated with the corresponding private key**; the private key itself stays on the requester’s side and is never part of the CSR sent to CAsimple.