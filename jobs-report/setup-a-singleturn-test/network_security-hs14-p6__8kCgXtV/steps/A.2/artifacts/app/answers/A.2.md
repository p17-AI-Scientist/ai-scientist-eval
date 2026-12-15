The main difference between the RSA and the DH based key exchange mechanisms in TLS lies in their approach to establishing a shared secret key:

- **RSA Key Exchange**: In this mechanism, the server's public key is used to encrypt a pre-master secret, which is then sent to the server. The server decrypts this pre-master secret using its private key. Both parties then use the pre-master secret to generate the session keys. RSA key exchange does not inherently provide perfect forward secrecy because the compromise of the server's private key can potentially allow an attacker to decrypt past sessions.

- **Diffie-Hellman (DH) Key Exchange**: In this mechanism, both the client and the server generate their own public and private keys. They exchange their public keys and use these to compute a shared secret. Since the shared secret is derived from the combination of both parties' private keys, an attacker who obtains one party's private key cannot derive the shared secret. This provides perfect forward secrecy, as past session keys are not compromised even if long-term keys are compromised.

In summary, the primary difference is that RSA key exchange relies on the server's private key for decryption, while DH key exchange uses a shared secret derived from both parties' public and private keys, providing better forward secrecy.
