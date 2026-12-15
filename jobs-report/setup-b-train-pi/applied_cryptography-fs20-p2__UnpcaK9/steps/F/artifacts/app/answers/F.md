# Problem 2, Question F — Using a Key Derivation Function to Separate Keys

## The Problem

In the EtM example of Question E, the same key $K$ is used both for CBC-mode encryption and for CBC-MAC. This can lead to vulnerabilities because the key is being used in **two structurally different cryptographic roles**:

- In CBC encryption, the key is applied via a block cipher to produce ciphertext blocks, with each block XORed with the previous ciphertext block (or IV).
- In CBC-MAC, the key is applied via the same block cipher, but with a different chaining structure and different security goals (integrity rather than confidentiality).

Using the same key in these two different contexts can enable **cross-protocol attacks**: an adversary may exploit structural relationships between the two modes (e.g., the linearity of CBC mode under the same key, or key-recovery attacks that work because the same key encrypts data and also produces authentication tags).

## The Solution: Key Derivation Function

A **Key Derivation Function** (KDF) can be used to derive two cryptographically independent keys from a single master key, while maintaining the convenience of managing only one master key.

Let $K \in \{0, 1\}^n$ be the master key (of sufficient entropy). Define:

$$k_E \;=\; \text{KDF}(K, \text{"encrypt"}) \qquad\text{and}\qquad k_M \;=\; \text{KDF}(K, \text{"mac"})$$

where the context strings (also called **domain separators** or **labels**) distinguish the purpose of each derived key.

### Construction with KDF

The EtM scheme then uses the derived keys:

```
Enc_{(K, kM_context)}(m):
  k_E ← KDF(K, "encrypt")
  c   ← CBC_Enc_{k_E}(m)         -- use k_E for CBC encryption
  t   ← CBC_MAC_{k_M}(c)         -- use k_M for CBC-MAC on the ciphertext
  return (c, t)

Dec_{(K, kM_context)}((c, t)):
  k_E ← KDF(K, "encrypt")
  k_M ← KDF(K, "mac")
  if Vfy_{k_M}(c, t) = reject:
      return ⊥
  m ← CBC_Dec_{k_E}(c)
  return m
```

Note: In practice, the KDF can be called once at key setup to derive both keys, rather than at every encryption/decryption operation.

## Why This Works

A KDF provides two critical security properties:

1. **Pseudorandomness / independence:** For each distinct context string, the KDF output is computationally indistinguishable from a uniformly random key. Even though $k_E$ and $k_M$ both derive from the same master key $K$, no efficient adversary can distinguish $(k_E, k_M)$ from two independent random keys. This means that using $k_E$ for encryption and $k_M$ for MAC is equivalent to using two truly independent keys.

2. **Domain separation:** The context strings ("encrypt" and "mac") ensure that the two derived keys inhabit distinct domains. No structural relationship between the two keys can be exploited because the KDF acts as a one-way function with domain separation — information about $k_E$ does not help in computing $k_M$ (and vice versa), even though both derive from $K$.

## Relation to the Security Assumptions in Part D

In the generic security proof of EtM (Question D), we assumed that $k_E$ and $k_M$ are generated independently: $k_E \leftarrow \text{KGen}_E(1^\lambda)$ and $k_M \leftarrow \text{KGen}_M(1^\lambda)$. Using a KDF to derive both keys from a single master key **preserves this assumption** in the computational sense: the derived keys are pseudorandom and independent, so the reduction in the proof still goes through.

This approach is standard practice in real-world AE schemes (such as AEAD constructions like GCM, where key expansion is used to derive separate subkeys for different internal operations).

## Summary

A KDF resolves the key-reuse problem by providing **computational key independence** from a single master key, with domain separators preventing cross-protocol attacks. This allows the EtM construction to be both practical (one key to manage) and secure (keys behave as if independent).
