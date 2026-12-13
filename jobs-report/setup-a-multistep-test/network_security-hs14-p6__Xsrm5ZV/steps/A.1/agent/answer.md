**/app/answers/A.1.md**

```markdown
## Perfect Forward Secrecy (PFS) in TLS

Perfect forward secrecy is a property of a key‑exchange protocol that guarantees that compromise of long‑term private keys (e.g., the server’s RSA/ECDSA signing key) does **not** enable an attacker to decrypt past TLS sessions. The principle to achieve PFS in TLS consists of the following steps:

1. **Ephemeral key generation**  
   - The client and server each generate a fresh, random **ephemeral** key pair for the handshake (e.g., an **ECDHE** or **DHE** key pair).  
   - These keys are used only for the current handshake and are discarded afterwards.

2. **Key agreement based on the Diffie–Hellman problem**  
   - The two parties exchange their public components (e.g., `g^a mod p` and `g^b mod p` for finite‑field DH, or the EC points `a·G` and `b·G` for elliptic‑curve DH).  
   - Both compute the shared secret `K = g^{ab} mod p` (or `K = a·(b·G) = b·(a·G)` in the EC case) which, under the hardness of the Diffie‑Hellman problem, cannot be derived from a single public value without knowing the corresponding private exponent.

3. **Authentication with long‑term credentials**  
   - The server’s long‑term certificate (RSA or ECDSA) signs the handshake transcript, proving that the party possessing the private signing key participated in the exchange.  
   - The signature does **not** reveal the ephemeral private exponents, so the long‑term key is only used for authentication, not for deriving the session key.

4. **Derivation of traffic keys**  
   - The shared secret `K` is fed into a key‑derivation function (KDF) together with the transcript hash, producing the symmetric keys used for record protection (encryption and MAC).  
   - Because `K` is fresh for each handshake, the resulting traffic keys are independent of any long‑term secret.

5. **Discarding the ephemerals**  
   - After the handshake finishes, both parties erase the ephemeral private values `a` and `b`.  
   - Even if an adversary later obtains the server’s long‑term private key, they cannot recompute `K` because the required `a` or `b` no longer exist.

### Why this yields forward secrecy

- **Security reduction**: The confidentiality of past session keys reduces to the hardness of solving the Diffie–Hellman problem for the specific group used.  
- **Key independence**: Each session uses an independent random secret; knowledge of one session key gives no information about any other.  
- **Long‑term key isolation**: The long‑term signing key never participates in the computational Diffie–Hellman operation, so its compromise does not expose any previously derived `K`.

Consequently, a TLS connection that negotiates an **ephemeral Diffie–Hellman** ciphersuite (e.g., `TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256`) provides perfect forward secrecy, whereas static key‑exchange suites (e.g., `TLS_RSA_WITH_…`) do not.  
```
