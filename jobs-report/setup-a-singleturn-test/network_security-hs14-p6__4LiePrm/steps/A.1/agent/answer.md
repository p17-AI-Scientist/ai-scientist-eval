# A.1 – Perfect Forward Secrecy in TLS

Perfect forward secrecy (PFS) guarantees that the compromise of long‑term private keys (e.g., the server’s RSA/ECDSA signing key) does **not** enable an attacker to decrypt past TLS sessions. In TLS this property is obtained by using **ephemeral key‑exchange** algorithms that generate a fresh short‑term secret for every handshake. The essential steps are:

1. **Ephemeral Diffie–Hellman (DHE or ECDHE).**  
   - The server selects a fresh random private exponent \(x\) (or scalar \(k\) for elliptic curves) and computes the corresponding public value \(g^{x}\) (or \(k\cdot G\)).  
   - The client does the same with its own random private exponent \(y\) (or scalar \(\ell\)) and sends \(g^{y}\).  

2. **Derivation of a shared secret.**  
   - Both parties compute the Diffie–Hellman shared secret:  
     \[
     \text{DH\_secret} = (g^{y})^{x} = (g^{x})^{y} = g^{xy}
     \]
     (or, on an elliptic curve, \(k\ell G\)).  
   - This value is never transmitted; it is reconstructed independently by client and server.

3. **Key‑material extraction.**  
   - The DH secret is fed into the TLS PRF (or HKDF) together with the handshake transcript to derive the symmetric keys for encryption, MAC, and IVs.  

4. **Authentication of the exchange.**  
   - The server signs its DH parameters (the **ephemeral** public value) with its long‑term private signing key (RSA/ECDSA). The client verifies the signature using the server’s public certificate. This prevents a man‑in‑the‑middle from injecting arbitrary DH values.

5. **Zero‑knowledge of long‑term keys.**  
   - Because the session keys are derived solely from the **ephemeral** DH secret, the long‑term signing key is only used for authentication, not for key derivation. Consequently, even if an adversary later obtains the server’s private signing key, they cannot recompute the DH secret for any recorded handshake, because the random exponents \(x\) and \(y\) are not stored anywhere.

**Why this yields PFS**

- Each TLS session uses a *new* random DH exponent pair \((x, y)\).  
- The DH secret \(g^{xy}\) is computationally infeasible to recover without knowledge of either \(x\) or \(y\) (by the Diffie–Hellman assumption).  
- The only data an attacker can record from the network are the public DH values \(g^{x}\) and \(g^{y}\) and the signed handshake transcript.  
- After the handshake, the attacker’s only hope of decrypting the session is to solve the DH problem, which is assumed hard. Possessing the server’s long‑term private key does not help because it was never involved in the creation of the DH secret.

Thus, employing **ephemeral Diffie–Hellman (DHE/ECDHE)** with authenticated signatures provides perfect forward secrecy for TLS connections.
