Let \(K_E \gets \mathsf{KGen}_E(1^k)\) and \(K_M \gets \mathsf{KGen}_M(1^k)\) be independent keys. For nonce-based encryption, the nonce is chosen by \(\mathsf{Enc}\) and included in the ciphertext; MAC inputs are assumed to use an unambiguous encoding, and tags are of fixed length or length-prefixed.

## Encrypt-then-MAC (EtM)

Encrypt the message first, then MAC the resulting ciphertext.

```text
Enc^{\mathrm{EtM}}_{K_E,K_M}(m):
    c <- Enc_{K_E}(m)
    t <- Tag_{K_M}(c)
    return (c,t)

Dec^{\mathrm{EtM}}_{K_E,K_M}(c,t):
    if Vfy_{K_M}(c,t) = 0 then return ⊥
    return Dec_{K_E}(c)
```

The tag authenticates the entire ciphertext, including the nonce/IV. Decryption verifies the tag before decrypting.

Security intuition: \(\mathrm{EtM}\) inherits IND-CPA from \(\mathsf{Enc}\) because the tag is a deterministic function of the already-secure ciphertext under an independent MAC key. It achieves INT-CTXT if the MAC is strongly unforgeable under chosen-message attack (sEUF-CMA; EUF-CMA suffices if the MAC is deterministic), since any new valid ciphertext either yields a MAC forgery or contradicts the MAC’s strong unforgeability. Thus EtM is the standard generic composition recommended for AE.

## MAC-then-Encrypt (MtE)

Authenticate the message first, then encrypt the message together with its tag.

```text
Enc^{\mathrm{MtE}}_{K_E,K_M}(m):
    t <- Tag_{K_M}(m)
    c <- Enc_{K_E}(m || t)
    return c

Dec^{\mathrm{MtE}}_{K_E,K_M}(c):
    m || t <- Dec_{K_E}(c)
    if decryption fails then return ⊥
    if Vfy_{K_M}(m,t) = 0 then return ⊥
    return m
```

Security intuition: IND-CPA is inherited from \(\mathsf{Enc}\), because the whole inner value \(m\|t\) is encrypted. However, INT-CTXT is not guaranteed by IND-CPA encryption plus a secure MAC alone. If the encryption scheme is malleable in a way that allows a new ciphertext to decrypt to the same valid \(m\|t\), an adversary can win the INT-CTXT game without forging a MAC tag. For example, if an encryption scheme accepts an ignored extra ciphertext bit, flipping that bit produces a new ciphertext that still decrypts to \(m\|t\), with a valid tag. Additional assumptions on the encryption scheme are needed for MtE to provide INT-CTXT; moreover, implementations that reveal padding errors before MAC verification can be vulnerable to padding-oracle attacks. Hence MtE is not generically secure for AE.

## Encrypt-and-MAC (E&M)

Encrypt the message and separately MAC the plaintext message.

```text
Enc^{\mathrm{E\&M}}_{K_E,K_M}(m):
    c <- Enc_{K_E}(m)
    t <- Tag_{K_M}(m)
    return (c,t)

Dec^{\mathrm{E\&M}}_{K_E,K_M}(c,t):
    m <- Dec_{K_E}(c)
    if decryption fails then return ⊥
    if Vfy_{K_M}(m,t) = 0 then return ⊥
    return m
```

Security intuition: E&M is not generically secure for AE. INT-CTXT can fail if the encryption scheme is malleable: an adversary may alter \(c\) to a new ciphertext \(c'\) that decrypts to the same message \(m\), while keeping the same valid tag \(t\). IND-CPA can also fail because the tag is computed directly on the plaintext; a secure MAC need only be unforgeable, not privacy-preserving, so the tag may leak information about \(m\). If the MAC is additionally a pseudorandom function and \(\mathsf{Enc}\) is IND-CPA, E&M may provide privacy in some settings, but it is not the recommended generic composition for authenticated encryption.

In summary, EtM is the secure generic composition under standard assumptions, while MtE and E&M require extra assumptions and are not generically AE-secure.
