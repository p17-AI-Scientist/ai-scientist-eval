# Generic Security and E&M

**Generic Security** in the context of Authenticated Encryption (AE) refers to the security of a construction that relies solely on the security of its underlying components (i.e., the encryption scheme and the MAC scheme) without assuming any specific properties or structures beyond their defined security notions. A generically secure AE scheme should achieve IND-CPA and INT-CTXT security assuming only that the underlying encryption and MAC schemes meet their respective security definitions.

**E&M (Encrypt & MAC) Construction**:
In the E&M construction, a message \( m \) is encrypted using a symmetric encryption scheme to produce a ciphertext \( c \), and then a MAC is computed over the ciphertext \( c \) using a separate key. The resulting authenticated ciphertext is the pair \( (c, t) \), where \( t \) is the MAC tag.

**Why E&M is Not Generically Secure**:

1. **IND-CPA Security**: E&M can achieve IND-CPA security if the encryption scheme is IND-CPA secure. This is because the MAC key is independent of the encryption key, and the MAC is computed after encryption, so it does not leak any information about the plaintext.

2. **INT-CTXT Security**: However, E&M fails to achieve INT-CTXT security generically. The issue arises from the fact that an adversary can create valid ciphertexts without knowing the encryption key by exploiting the malleability of the encryption scheme. Specifically, if the encryption scheme is deterministic or has some predictable structure, an adversary can modify the ciphertext in a way that the MAC remains valid. For example, if the encryption scheme is deterministic, an adversary can flip bits in the ciphertext and recompute the MAC tag accordingly, potentially creating a valid authenticated ciphertext for a different plaintext.

**Example Attack**:
Consider a deterministic encryption scheme \( E \). Given a valid authenticated ciphertext \( (c, t) \), an adversary can:
1. Choose a different ciphertext \( c' \) (e.g., by flipping bits in \( c \)).
2. Compute the MAC tag \( t' \) for \( c' \) using the same MAC key.
3. Submit \( (c', t') \) as a valid authenticated ciphertext.

If the encryption scheme is deterministic, \( c' \) will decrypt to a different plaintext, and the adversary has successfully created a valid ciphertext for a plaintext it did not know, violating INT-CTXT security.

Thus, E&M is not generically secure because it does not guarantee INT-CTXT security under all possible encryption schemes, even if the underlying encryption and MAC schemes are secure on their own.
