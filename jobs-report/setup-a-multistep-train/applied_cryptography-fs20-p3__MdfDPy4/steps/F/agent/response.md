# Problem F – Minimal, secure modification of the protocol  

The vulnerability stems from **textbook RSA** (no padding) together with the
server’s deterministic truncation and hashing of the decrypted value.
To obtain IND‑CCA security while changing as little of the existing
design as possible, we replace the raw RSA encryption by a **standard
RSA‑based key‑encapsulation mechanism (KEM)** that already contains a
secure padding layer.

--------------------------------------------------------------------

## 1.  Use RSA‑OAEP (or RSA‑KEM) for encryption  

* **Key generation** – unchanged: the server holds \((N,e,d)\).
* **Client side** (key transport)  

  1. Generate a fresh 256‑bit session key \(K\).  
  2. Apply the OAEP encoding (with a hash function such as SHA‑256) to
     \(K\) obtaining a padded string \(X = \text{OAEP}_{\text{SHA‑256}}(K,
     \text{label}=∅)\) of length equal to the RSA modulus size (3072 bits).  
  3. Compute the ciphertext  

     \[
     C = X^{\,e}\pmod N .
     \]

  4. Send \(C\) to the server.

* **Server side**  

  1. Decrypt \(C\) to obtain \(X' = C^{\,d}\bmod N\).  
  2. Apply the OAEP inverse (OAEP decoding) to recover \(K\).  
  3. Use this \(K\) directly as the symmetric key for the subsequent
     authenticated‑encryption (AE) messages.

The OAEP layer **breaks the multiplicative homomorphism**: multiplying a
ciphertext by \(2^{et}\) no longer results in a ciphertext that decrypts
to a predictable transformation of the plaintext, because the OAEP
encoding is a *randomized, non‑linear* function.  Consequently the attack
described in Question E cannot be performed.

--------------------------------------------------------------------

## 2.  Why this is minimally invasive  

| Existing component | Change required |
|--------------------|-----------------|
| RSA key pair generation | none (same \((N,e,d)\) can be reused) |
| Client’s random `R` | replace with a direct generation of the 256‑bit key \(K\) (still a single random value) |
| Server’s decryption | replace textbook RSA + truncation + hash with “RSA‑OAEP decode → obtain \(K\)” (single library call) |
| Subsequent AE usage | unchanged – now uses the same \(K\) |
| Network messages | still a single RSA ciphertext \(C\) followed by the AE‑encrypted confirmation; the message format is identical. |

Only **one line of code** on each side (the OAEP encode/decode) is added;
all other protocol logic (sending one ciphertext, using the derived key)
remains exactly as before.

--------------------------------------------------------------------

## 3.  Security argument  

The RSA‑OAEP construction is provably IND‑CCA secure under the **RSA
Assumption** (hardness of the RSA problem) and the **random‑oracle
model** for the hash function used inside OAEP (e.g. SHA‑256).  By
definition, an IND‑CCA secure scheme resists exactly the type of
adaptive chosen‑ciphertext attacks exploited in the original design.
Therefore, after the modification the protocol satisfies the standard
security requirement for public‑key key‑transport.

--------------------------------------------------------------------

## 4.  Alternative equally lightweight option  

If a full OAEP implementation is undesirable, one can use a **Hybrid
KEM/DEM** construction:

1. Client generates a fresh random 256‑bit seed \(s\).  
2. Compute \(C = \text{Enc}_{\text{RSA‑OAEP}}(s)\).  
3. Derive the session key as \(K = \text{HKDF}(s,\text{info})\).

The KEM part is still RSA‑OAEP, while the DEM (the HKDF+AE) is unchanged.
Again only the OAEP wrapper is added.

--------------------------------------------------------------------

## 5.  Conclusion  

To make the protocol secure with minimal changes, replace the raw
textbook RSA encryption with a **standard RSA padding scheme** such as
**RSA‑OAEP** (or an RSA‑based KEM).  This single modification eliminates
the multiplicative homomorphism that allowed the bit‑recovery attack,
while preserving the overall structure, message flow, and key sizes of
the original design.  