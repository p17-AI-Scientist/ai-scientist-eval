Perfect forward secrecy (PFS) in TLS is achieved by using **ephemeral Diffie–Hellman key exchange**, i.e. DHE or ECDHE, rather than RSA key transport or static DH.

For each connection, the server (and, depending on the TLS version/mode, the client) generates a fresh ephemeral DH/ECDH key pair. The long-term server certificate/private key is used only to **authenticate** the ephemeral exchange, e.g. by signing the handshake transcript or the ephemeral public parameters. The session keys are then derived from the DH/ECDH shared secret computed from the ephemeral private keys.

The ephemeral private keys are used only for that connection and are discarded afterward. Therefore, if the server’s long-term private key is later compromised, an attacker can impersonate the server in future connections but cannot recover past session keys from recorded TLS traffic, because those depend on ephemeral secrets that no longer exist. This property is PFS.
