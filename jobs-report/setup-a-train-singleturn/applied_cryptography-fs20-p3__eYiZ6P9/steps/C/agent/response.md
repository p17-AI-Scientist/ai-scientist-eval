

In the IND-CCA security game, a public-key encryption scheme is secure if no polynomial-time adversary can distinguish between the encryption of two chosen challenge messages $m_0$ and $m_1$ with probability significantly better than $1/2$, even when granted adaptive access to a decryption oracle (restricted from querying the challenge ciphertext).

If the encryption algorithm $\text{Enc}$ is deterministic, then for any fixed public key $pk$ and message $m$, the ciphertext $c = \text{Enc}(pk, m)$ is uniquely determined. An adversary $\mathcal{A}$ can exploit this property with a trivial attack that breaks IND-CCA security (and does not even require the decryption oracle):

1. $\mathcal{A}$ receives the public key $pk$ from the challenger.
2. $\mathcal{A}$ selects two distinct messages $m_0, m_1$ of equal length and submits them to the challenger as the challenge pair.
3. $\mathcal{A}$ locally computes $c_0 \leftarrow \text{Enc}(pk, m_0)$ using only the public key.
4. The challenger chooses a uniform bit $b \in \{0, 1\}$ and returns the challenge ciphertext $c^* = \text{Enc}(pk, m_b)$.
5. Due to determinism, if $b=0$ then $c^* = c_0$. If $b=1$, then $c^* = \text{Enc}(pk, m_1) \neq c_0$ (since $m_0 \neq m_1$ and $\text{Enc}$ is a well-defined function).
6. $\mathcal{A}$ checks whether $c^* = c_0$. If equal, $\mathcal{A}$ outputs $b' = 0$; otherwise, $\mathcal{A}$ outputs $b' = 1$.

This strategy allows $\mathcal{A}$ to guess $b$ with certainty, i.e., $\Pr[b' = b] = 1$. The adversary's advantage in the IND-CCA game is:
$$\text{Adv}_{\mathcal{A}}(\lambda) = \left| \Pr[b' = b] - \frac{1}{2} \right| = \frac{1}{2},$$
which is a constant non-negligible value. Since IND-CCA security requires the advantage of every efficient adversary to be negligible in the security parameter, any PKE scheme with deterministic encryption fundamentally fails to meet this security notion. (Note: this attack also trivially breaks the weaker IND-CPA notion, as it requires zero decryption oracle queries.)