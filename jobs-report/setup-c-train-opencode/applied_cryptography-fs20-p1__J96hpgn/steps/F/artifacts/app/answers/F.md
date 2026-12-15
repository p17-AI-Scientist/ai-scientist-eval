# Problem 1 – Question F

## High‑level security argument for the Carter‑Wegman MAC

The scheme is defined as follows:

- **Keys**: two independent secret keys \(K_1 \in \mathcal{K}\) and \(K_2 \in \mathcal{K}\).
- **Tag generation** for a nonce \(N \in \mathcal{N}\) and a message \(M \in \mathcal{M}\):
  \[\text{Tag}_{K_1,K_2}(N,M) \,=\, F(K_1, N) \, + \, H(K_2, M)\]
  where \(+\) is a group operation on the tag space \(\mathcal{T}\) (e.g. addition modulo \(2^{n}\)).
- **Verification** simply recomputes the same expression and checks equality.

We argue security in the **strong‑unforgeability under a nonce‑based chosen‑message attack (SUF‑NC‑CMA)** model.  The adversary receives a Tag oracle that, on each query, must be given a *fresh* nonce (the oracle rejects repetitions).  After any number of queries, the adversary outputs a candidate forgery \((N^*,M^*,T^*)\).  The forgery is successful if the verification accepts and the pair \((N^*,M^*)\) was not previously queried **or** the tag differs from the one previously given for the same pair.

The analysis splits into two exhaustive cases.

---

### Case i – Fresh nonce (\(N^*\) never queried)

For a nonce never seen before, the value \(F(K_1,N^*)\) is *independent* of everything the adversary has observed, because:

1. \(F\) is a PRF, hence its output on a new input is computationally indistinguishable from a uniform random element of \(\mathcal{T}\).
2. The adversary’s view consists of tuples \((N_i, M_i, F(K_1,N_i)+H(K_2,M_i))\) for previously queried nonces \(N_i\).  Since each \(N_i\) is different from \(N^*\), the PRF outputs are independent.

Consequently, from the adversary’s perspective the tag it must output is
\[T^* = F(K_1,N^*) + H(K_2,M^*)\]
where \(F(K_1,N^*)\) is a uniformly random (or PRF‑indistinguishable) element, and \(H(K_2,M^*)\) is a value unknown to the adversary because the key \(K_2\) is secret.  Even if the adversary knew \(H(K_2,M^*)\) (which it cannot), it would still need to guess the random PRF component.

Thus the probability of correctly guessing the tag is at most \(1/|\mathcal{T}|\), i.e. negligible.  Formally, the reduction to the PRF security game shows that any non‑negligible forging advantage would yield a distinguisher that breaks the PRF.

---

### Case ii – Reused nonce (\(N^* = N_j\) for some oracle query)

Now the adversary has seen the tag for the same nonce with some (possibly different) message:
\[T_j = F(K_1,N_j) + H(K_2,M_j)\]
It wishes to output a forgery \((N_j,M^*,T^*)\) with either a new message \(M^*\neq M_j\) or a new tag for the same message.

Rewrite the verification condition:
\[T^* = F(K_1,N_j) + H(K_2,M^*)\]
Subtracting the known tag \(T_j\) (using the group inverse “‑”) gives
\[T^* - T_j = H(K_2,M^*) - H(K_2,M_j)\, .\]
All terms involving the PRF cancel because the same nonce \(N_j\) is used.
The adversary therefore needs to produce a pair of messages \(M_j, M^*\) such that the *difference* of their hash values equals the value \(\Delta = T^* - T_j\) it chooses.

By definition of an \(\epsilon\)-DUHF, for any fixed \(\Delta\) and any distinct messages the probability (over a random \(K_2\)) that
\[H(K_2,M^*) - H(K_2,M_j) = \Delta\]
holds is at most \(\epsilon\).  Hence, even with full freedom to choose \(M^*\) and \(\Delta\), the adversary’s success probability is bounded by \(\epsilon\), which is negligible for a good DUHF.

In other words, after the PRF component cancels, forging reduces to predicting a specific difference of the hash outputs; the DUHF property guarantees this is hard.

---

## Conclusion

- **Fresh‑nonce forgeries** are prevented by the PRF: the unknown, pseudorandom term \(F(K_1,N^*)\) makes the tag indistinguishable from random, giving only a negligible guessing chance.
- **Reused‑nonce forgeries** are prevented by the \(\epsilon\)-DUHF property: the PRF terms cancel, leaving the adversary to guess a particular difference of two hash outputs, which is bounded by \(\epsilon\).

Therefore, the Carter‑Wegman construction yields a strongly unforgeable nonce‑based MAC, assuming the underlying PRF is secure and the hash function satisfies the \(\epsilon\)-DUHF definition.