# Certificate Pinning

Certificate pinning is a security mechanism used to prevent man-in-the-middle (MITM) attacks by ensuring that a client only accepts certificates that are "pinned" to a specific public key or certificate. This is achieved by:

1. **Storing a Known Certificate or Public Key**: The client stores the expected certificate or public key of the server during the initial setup or configuration.

2. **Verification During Connection**: When the client establishes a TLS connection, it verifies that the server's certificate matches the pinned certificate or public key. If there is a mismatch, the connection is rejected.

This method enhances security by reducing the reliance on the public Certificate Authority (CA) infrastructure, thereby mitigating risks associated with compromised or misissued certificates.
