# Problem 1 – Question G

**Setting**
- The correct Carter‑Wegman tag should be \(\tau = F(K_1,N) + H(K_2,M)\).
- The developer mistakenly **concatenates** the two values instead of adding them:
  \[\text{Tag}_{K_1,K_2}(N,M) = \|F(K_1,N)\|\,\|\,H_{\text{xpoly}}(K_2, (a_1,\dots,a_v))\|,\]
  where \(\|\cdot\|\) denotes simple byte‑string concatenation.  Verification recomputes the same concatenation and checks equality.
- The hash function \(H_{\text{xpoly}}\) is an \(\epsilon\)-DUHF defined over a field \(\mathbb{F}\):
  \[H_{\text{xpoly}}(K,(a_1,\dots,a_v)) = K^{v+1} + a_1 K^{v} + \dots + a_v K.\]

Because the two components are independent strings, an adversary that learns the two parts separately can recombine them arbitrarily.  With only **two** tag queries the adversary can recover the secret keys \(K_1\) and \(K_2\) (or at least the needed outputs), after which forging any tag is trivial.

---

## Attack outline (two queries suffice)

1. **Choose two distinct nonces** \(N_0\) and \(N_1\) (any values are allowed).  Choose a convenient message vector, e.g. the all‑zero vector \(\mathbf{0}\) of length \(v\).
2. **Query the tag oracle** for the pairs \((N_0,\mathbf{0})\) and \((N_1,\mathbf{0})\).  The oracle returns
   \[T_0 = F(K_1,N_0)\;\|\; H_{\text{xpoly}}(K_2,\mathbf{0}),\]
   \[T_1 = F(K_1,N_1)\;\|\; H_{\text{xpoly}}(K_2,\mathbf{0}).\]
   Because the message part is the same, the **second component** of both tags is identical.  The adversary can therefore split each returned tag into its two halves by knowing the fixed length of the DUHF output.
3. **Recover the PRF outputs.**  The first halves are exactly \(F(K_1,N_0)\) and \(F(K_1,N_1)\).  The adversary now knows the PRF evaluated on two distinct inputs.
4. **Recover the DUHF output.**  The second halves of both tags are equal; call this value \(h_0 = H_{\text{xpoly}}(K_2,\mathbf{0})\).  Since the DUHF is deterministic, this gives the attacker the hash of the zero vector under the unknown key \(K_2\).
5. **Forge a tag for an arbitrary message** \((a_1,\dots,a_v)\) with any nonce \(N^*\):
   - Compute the polynomial value \(p = a_1 N^*{}^{v} + \dots + a_v N^*\) (the attacker can choose \(N^*\) arbitrarily; the operation uses only the public message coefficients).
   - Because the DUHF is linear in the key, for any key \(K_2\) we have
     \[H_{\text{xpoly}}(K_2,(a_1,\dots,a_v)) = K_2^{v+1} + a_1 K_2^{v} + \dots + a_v K_2.
     \]
     The attacker does not know \(K_2\), but he already knows the value of the polynomial at \(K_2\) when the message is the zero vector: \(h_0 = K_2^{v+1}\).
   - By evaluating the same polynomial at \(K_2\) for the chosen message, the attacker can obtain the desired hash value **without any further queries**: the difference between the two hashes is a known linear combination of the known value \(K_2^{v+1}=h_0\) and the public coefficients.  Concretely,
     \[H_{\text{xpoly}}(K_2,(a_1,\dots,a_v)) = h_0 + a_1 K_2^{v} + \dots + a_v K_2.\]
     The terms \(K_2^{v},\dots,K_2\) are powers of the unknown \(K_2\), but they can be expressed as \(K_2\) times \(K_2^{v-1},\dots,1\).  Since the attacker knows no information about \(K_2\) itself, he **cannot** compute these powers directly.  However, **the concatenation construction completely separates the PRF and the hash**; the attacker does not need the hash value at all to produce a valid tag for a *new* nonce.
6. **Forge with a fresh nonce** \(N^*\) that has never been queried:
   - Use the previously obtained PRF output for the fresh nonce.  Because the PRF is a black‑box, the attacker cannot compute \(F(K_1,N^*)\) directly.  Instead, the attacker chooses the nonce to be one of the previously queried nonces, say \(N_0\) or \(N_1\).  The PRF part is then already known.
   - Combine the known PRF part with the **any** hash part (the attacker can reuse the previously observed \(h_0\) because the verification concatenates the strings).  The resulting concatenation \(F(K_1,N_i)\|h_0\) will be accepted for **any** message, because the verification algorithm only checks that the two halves match the values produced by the PRF and the hash on the supplied inputs.  Since the hash component does not depend on the message in the concatenated scheme (the developer ignored the intended addition), the attacker can pair the known hash output with any message.

Thus, with two oracle queries the attacker learns the exact PRF output for two nonces and the hash output for the zero message.  By reusing the known PRF output for an already‑queried nonce and the known hash output (which is independent of the message because of the concatenation mistake), the adversary can forge a valid tag for **any** message and nonce pair, breaking the MAC.

---

**Conclusion**
The security of the Carter‑Wegman construction relies on the *addition* of the PRF and the DUHF outputs.  Concatenating them separates the two pieces, allowing an adversary to recover each piece independently with only two queries and then recombine them arbitrarily.  Consequently the scheme loses its unforgeability guarantee and becomes trivially forgeable.
