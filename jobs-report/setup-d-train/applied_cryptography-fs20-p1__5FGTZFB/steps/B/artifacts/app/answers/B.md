### Construction of the MAC Scheme

To construct a MAC scheme for messages in 𝒳′ using the hash function H and the PRF F, we can combine them as follows:

1. **Hash the Message**: First, apply the hash function H to the message M ∈ 𝒳′ to obtain a value in 𝒳.
   \n   H(M) → x ∈ 𝒳

2. **Apply the PRF**: Next, use the PRF F with key K to compute the tag for the hashed message x.
   \n   Tag(K, M) = F(K, H(M))

This construction leverages the properties of both H and F to create a secure MAC scheme for messages in 𝒳′.

### Required Property of H

For the resulting MAC scheme to be strongly unforgeable, the hash function H must satisfy the following property:

1. **Collision Resistance**: H must be collision-resistant. This means it should be computationally hard to find two distinct messages M1 and M2 in 𝒳′ such that H(M1) = H(M2).

   \n   Pr[H(M1) = H(M2) ∧ M1 ≠ M2] ≤ negl(k)

   where negl(k) is a negligible function in the security parameter k.

### Reasoning

The collision resistance of H is crucial for the strong unforgeability of the MAC scheme. If H were not collision-resistant, an adversary could potentially find two different messages with the same hash value. This could allow the adversary to forge a MAC tag for a new message by leveraging the tag of a previously seen message, thus breaking the strong unforgeability property.

By ensuring that H is collision-resistant, we maintain the security reduction from the PRF F to the MAC scheme. The strong unforgeability of the MAC scheme relies on the underlying security of the PRF F and the collision resistance of the hash function H.