A certificate signing request (CSR, typically PKCS#10) contains the **subject’s public key** (e.g. the web server’s RSA/ECDSA public key) together with metadata such as the subject name and requested extensions (e.g. SANs). It does **not** contain the corresponding private key.

The CSR is **signed with the subject’s private key** matching the included public key. This signature proves possession of the private key, but the private key itself remains on the requester’s side and is never sent to the CA.

So the key material in the CSR is: the **public key being certified**, plus a **signature made with the corresponding private key**. No CA private key and no secret/private key of the requester is part of the CSR.
