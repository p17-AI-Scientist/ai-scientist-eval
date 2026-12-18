**Question F – Minimal fix to obtain a secure protocol**

The attack described in part E exploits two facts of the textbook RSA construction  

1. **Multiplicative homomorphism** – a ciphertext can be multiplied by a known factor
   \(2^{et}\) and the corresponding plaintext is multiplied by \(2^{t}\) (mod \(N\)).  
2. **Missing integrity / padding** – the server accepts *any* valid RSA ciphertext
   and then discards the most‑significant bits of the plaintext before hashing.

Because the decryption algorithm is completely malleable, an adversary can
choose a value of \(t\) that forces the low‑order 1024 bits of the decrypted
plaintext to a value he knows (e.g. all zeros).  The hash of those bits is then
the session key \(K\), which the attacker learns immediately.  Hence the
protocol is not IND‑CCA secure.

The *minimal* change that removes the attack is to replace the **textbook RSA
encryption** by a **CCA‑secure padded RSA scheme** and to stop discarding part
of the plaintext.  The widely‑standardised construction that satisfies exactly
these requirements is **RSA‑OAEP** (Optimal Asymmetric Encryption Padding)
[PKCS #1 v2.2].

---------------------------------------------------------------------

### 1.  Replace the encryption/decryption algorithms

| Original algorithm | Revised algorithm (minimal change) |
|--------------------|-------------------------------------|
| **Enc\(_{pk}\)(\(R\))** = \(R^{e}\bmod N\) (deterministic) | **Enc\(_{pk}\)(\(K\))** = OAEP\(_{e,N}\)(\(K\)) – i.e. generate a random OAEP seed, apply the OAEP encoding to the 256‑bit session key \(K\) (or to a 256‑bit random value that is later hashed), and RSA‑encrypt the resulting OAEP block. |
| **Dec\(_{sk}\)(\(C\))** = \(C^{d}\bmod N\) → truncate low 1024 bits → \(K = {\rm SHA256}(R')\) | **Dec\(_{sk}\)(\(C\))** = RSA‑decrypt to obtain an OAEP block, run the OAEP decoding; if the decoding fails the ciphertext is rejected.  The decoded block yields a uniformly random 256‑bit value \(K\) directly (or a 256‑bit seed that is hashed).  No truncation is performed. |

*Why this is enough*

* **Non‑malleability** – OAEP encoding is *probabilistic* and includes a
  redundancy check (the mask‑generation functions).  Any ciphertext that is
  altered (e.g. multiplied by \(2^{et}\)) will, with overwhelming probability,
  cause the OAEP decoding to fail, and the server will simply reject the
  message.  Therefore the multiplicative attack of part E no longer yields a
  useful plaintext.

* **CCA security** – RSA‑OAEP has been proved IND‑CCA secure under the
  RSA‑assumption in the random‑oracle model.  Consequently, an adversary who
  can query a decryption oracle (as in the IND‑CCA game) cannot obtain any
  non‑trivial information about the encrypted key.

* **No need to truncate** – The OAEP output is already uniformly random over
  the full length of the RSA modulus (minus the OAEP overhead).  Using the
  whole decoded block (or the 256‑bit seed extracted from it) as the session
  key does not leak any information, and the unnecessary truncation that
  created the attack surface disappears.

---------------------------------------------------------------------

### 2.  Concrete protocol after the modification

1. **Client side**  
   * Generate a fresh 256‑bit session key \(K\).  
   * Compute \(C = {\rm RSA\text{-}OAEP}_{pk}(K)\).  
   * Send \(C\) to the server.

2. **Server side**  
   * Decrypt \(C\) with RSA‑OAEP: obtain \(K'\).  
   * Verify that OAEP decoding succeeded; if not, abort the session.  
   * Use \(K' (=K)\) as the symmetric key for the subsequent AE
     (e.g. AES‑GCM) and for encrypting the confirmation message.

All remaining steps of the original protocol (authenticated encryption,
subsequent data exchange, etc.) stay unchanged.

---------------------------------------------------------------------

### 3.  Security argument (rigorous but concise)

*Let \(\mathcal{A}\) be any PPT adversary that interacts with the protocol
as in the IND‑CCA game.*

* Because the only cryptographic primitive that carries the secret value is
  RSA‑OAEP, the adversary’s view consists of (i) a ciphertext \(C^{*}\) that
  encrypts the unknown key \(K\) and (ii) answers to any decryption queries that
  are **not** equal to \(C^{*}\).  By the IND‑CCA security of RSA‑OAEP,
  \(\mathcal{A}\) cannot distinguish whether the hidden key is the one
  encrypted in \(C^{*}\) or a randomly chosen key of the same length, except
  with negligible advantage \(\epsilon\).

* The OAEP decoding step prevents the adversary from exploiting RSA’s
  multiplicative structure: any query of the form
  \(C' = 2^{et} C^{*}\bmod N\) causes the OAEP decoder to reject with probability
  \(1 - 2^{-\lambda}\) (where \(\lambda\) is the security parameter, e.g. 128
  bits).  Hence the decryption oracle never returns a usable value that would
  reveal low‑order bits of the plaintext.

* Consequently, the adversary’s advantage in recovering the session key
  \(K\) is bounded by the negligible \(\epsilon\) of RSA‑OAEP, which satisfies
  the required \((q_{d}, t, \epsilon)\)-IND‑CCA security definition.

---------------------------------------------------------------------

### 4.  Minimality of the change

* The RSA modulus \(N\) and public exponent \(e\) stay exactly as before; the
  only algorithmic addition is the OAEP encoding/decoding, which can be
  implemented as a thin wrapper around the existing modular exponentiation
  routine.

* No extra keys, certificates, or protocol rounds are introduced.  The client
  and server continue to exchange a single ciphertext and a single confirmation
  message, preserving the original communication pattern.

* All other components (the authenticated‑encryption scheme, the hash
  function, the size of the modulus) remain untouched.

---------------------------------------------------------------------

**In summary:**  
Replace the textbook RSA encryption by **RSA‑OAEP** (or any other
standard CCA‑secure RSA‑based KEM) and stop truncating the decrypted block.
The resulting protocol keeps the same parameters and message flow while
eliminating the multiplicative malleability that broke the original design,
thereby achieving IND‑CCA security with only a minimal, well‑studied modification.
