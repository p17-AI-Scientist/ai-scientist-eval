# Problem 3 — Question F: Minimally Invasive Fix for the Insecure Protocol

## The Core Vulnerability

As established in Question E, the scheme fails because **textbook RSA is deterministic and malleable**. The attacker can multiply the ciphertext by $s^e \bmod N$, causing the decrypted value to be scaled by $s$, and then exploit the truncation-and-hash key derivation combined with the AE verification oracle to recover the secret value $R$ bit by bit.

## The Fix: Replace Textbook RSA with RSA-OAEP

The **minimal change** that secures the protocol is to replace the client's textbook RSA encryption with **RSA-OAEP (Optimal Asymmetric Encryption Padding)**:

### Modified Client Procedure

1. The client selects $R \xleftarrow{\$} \{0, 1\}^{1024}$ as before.
2. Instead of computing $C^* = R^e \bmod N$, the client computes:

   $$C^* = \mathsf{RSA\text{-}OAEP.Enc}(\mathsf{pk}, R) = R^e \cdot \mathsf{OAEP}(R) \bmod N,$$

   where $\mathsf{RSA\text{-}OAEP}$ is a randomized padding scheme. Concretely, $\mathsf{OAEP}$ works by mixing $R$ with fresh random bits using a cryptographic hash function (e.g., SHA-256) and a Feistel-like structure before raising to the RSA power.
3. The client sends $C^*$ to the server.

### Modified Server Procedure

1. The server computes $R' = \mathsf{RSA\text{-}OAEP.Dec}(\mathsf{sk}, C^*)$ using the private key and the OAEP unpadding procedure.
2. The server truncates $R'$ to its least significant 1024 bits and derives $K = \mathsf{SHA\text{-}256}(R')$ as before.
3. The server sends $\mathsf{AE}_{K}(M_{\mathsf{fixed}})$ back to the client as before.
4. The key $K$ is used to protect subsequent communications as before.

**Nothing else changes.** The modulus $N$, the exponent $e = 65537$, the truncation step, the hash function, and the AE-based server response are all left exactly as the developer originally designed them.

## Why This Fix Works

### 1. Elimination of Malleability

RSA-OAEP is a **randomized** padding scheme. The same message $R$ produces different ciphertexts on each encryption, because fresh random bits are mixed in during padding. More importantly, given a ciphertext $C = \mathsf{RSA\text{-}OAEP.Enc}(\mathsf{pk}, R)$, the adversary **cannot compute** a related valid ciphertext $C' = \mathsf{RSA\text{-}OAEP.Enc}(\mathsf{pk}, R')$ for any chosen $R'$ — unlike textbook RSA, which allows multiplication by $s^e$.

This directly thwarts Step 1 of the attack in Question E: the attacker can no longer produce the ciphertexts $2^{et} \cdot C^* \bmod N$ that correspond to modified plaintexts $2^t \cdot R$.

### 2. IND-CCA2 Security

RSA-OAEP is provably IND-CCA2-secure in the random-oracle model (Fujisaki, Okamoto, Pointcheval, Stern, 2000). This means that even if the adversary has access to a decryption oracle (the server), they cannot distinguish encryptions of two chosen messages. This directly rules out the entire attack framework of Question E.

### 3. Why the Hash Function Still Doesn't Need to Change

The developer's hash function was not the vulnerability — it was a red herring that could not protect against malleability. Since RSA-OAEP prevents the attacker from producing any useful related ciphertexts in the first place, there is no need to change the hash function or the key derivation step. The hash continues to serve its legitimate purpose: compressing the 1024-bit value $R$ into a fixed-length 256-bit session key suitable for use in symmetric AE schemes.

### 4. Why the Truncation Does Not Need to Change

The truncation step was only dangerous because textbook RSA was malleable, allowing the attacker to manipulate the bits of the decrypted value. With RSA-OAEP, the attacker cannot manipulate the plaintext at all — any tampering with the ciphertext results in a random-looking value after OAEP unpadding (which will fail the integrity check with overwhelming probability), and thus produces an effectively random truncated result that gives the attacker no useful information.

## Why This Is Minimally Invasive

| Component | Original | Modified |
|---|---|---|
| Client encryption | Textbook RSA | RSA-OAEP |
| Modulus size | 3072 bits | 3072 bits (unchanged) |
| Public exponent $e$ | 65537 | 65537 (unchanged) |
| Key derivation | SHA-256 of truncated $R$ | SHA-256 of truncated $R$ (unchanged) |
| Server AE encryption | As designed | As designed (unchanged) |
| Truncation | Truncate to 1024 bits | Truncate to 1024 bits (unchanged) |
| Subsequent AE-protected communications | As designed | As designed (unchanged) |

The only change is **on the client's encryption side**: replacing one line of code (textbook RSA encryption) with another line of code (RSA-OAEP encryption). The server-side decryption changes only to match the new padding scheme, which is a trivial implementation adjustment. All other components — the modulus, the exponent, the key derivation, the truncation, the AE protocol, the key usage — remain exactly as the developer specified.

## Conclusion

By replacing textbook RSA encryption with RSA-OAEP, the protocol achieves IND-CCA2 security against adaptive chosen-ciphertext attacks. This single change eliminates the malleability that was the root cause of the attack in Question E, while preserving all other design choices made by the developer. This is the standard, well-understood fix used in practice for exactly this class of vulnerability.
