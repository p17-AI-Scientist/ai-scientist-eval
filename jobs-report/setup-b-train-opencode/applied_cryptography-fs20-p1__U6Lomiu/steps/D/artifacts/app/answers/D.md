# Problem 1 – Question D

## Syntax of a nonce‑based MAC
A **nonce‑based Message Authentication Code (MAC)** is a 3‑tuple of probabilistic polynomial‑time algorithms
\[\mathsf{MAC} = (\mathsf{KGen},\mathsf{Tag},\mathsf{Vfy})\]
operating over the following finite sets:

* Security parameter \(\lambda \in \mathbb{N}\).
* Key space \(\mathcal{K}_\lambda\) (typically \(\{0,1\}^k\) with \(k = \operatorname{poly}(\lambda)\)).
* Message space \(\mathcal{M}\) (any binary strings, or a specified domain).
* **Nonce space** \(\mathcal{N}_\lambda\) – a set from which a *fresh* value must be drawn for each invocation of \(\mathsf{Tag}\).  Freshness is formalised as:
  \[\Pr\bigl[N_i = N_j\bigr] \leq \mathsf{negl}(\lambda)\quad\text{for any two distinct Tag calls}\]
  (or the scheme may require a deterministic, never‑repeating counter).
* Tag space \(\mathcal{T}\) (typically a fixed‑length string).

The three algorithms are defined as follows:

1. **Key generation**
   \[ (K,\mathsf{st}) \leftarrow \mathsf{KGen}(1^\lambda). \]
   The algorithm outputs a secret key \(K\) and optionally *state* \(\mathsf{st}\) that may contain a counter or other nonce‑generation data.  The state is kept by the party that will later call \(\mathsf{Tag}\).

2. **Tagging**
   \[ (T,\mathsf{st}') \leftarrow \mathsf{Tag}_K(M,N,\mathsf{st}). \]
   Input: secret key \(K\), message \(M \in \mathcal{M}\), a **nonce** \(N \in \mathcal{N}_\lambda\) that must be fresh, and the current internal state.  Output: a tag \(T \in \mathcal{T}\) and an updated state \(\mathsf{st}'\) (e.g., an incremented counter).  The algorithm may be deterministic or probabilistic; the only requirement is that the same \((K,M,N)\) always yields the same tag when the same state is used.

3. **Verification**
   \[ b \leftarrow \mathsf{Vfy}_K(M,N,T). \]
   Input: secret key \(K\), message \(M\), nonce \(N\), and a candidate tag \(T\).  Output \(b\in\{0,1\}\) where \(1\) denotes *accept* and \(0\) denotes *reject*.

The verification algorithm must be **public‑key‑free** – it uses only the secret key (as in a symmetric MAC) – and must run in polynomial time.

## Correctness condition
Correctness captures the behavior of an honest party that uses the same key and a fresh nonce for each tag.

> **Correctness.** For every security parameter \(\lambda\), for every key‑state pair \((K,\mathsf{st})\) output by \(\mathsf{KGen}(1^\lambda)\), for every message \(M\in\mathcal{M}\) and for every nonce \(N\in\mathcal{N}_\lambda\) that is fresh with respect to the current state, let \((T,\mathsf{st}') = \mathsf{Tag}_K(M,N,\mathsf{st})\). Then
> \[ \Pr\bigl[ \mathsf{Vfy}_K(M,N,T) = 1 \bigr] = 1. \]
> The probability is taken over any randomness used by \(\mathsf{Tag}\) (or \(\mathsf{KGen}\)).

In words: *if the verifier is given exactly the message, the same fresh nonce, and the tag produced by the honest tag algorithm, verification must always accept.*

The definition also implies **consistency of the nonce generator**: the same pair \((K,N)\) must never be used twice (unless the scheme explicitly tolerates it).  When the nonce is generated internally, the state update returned by \(\mathsf{Tag}\) guarantees that subsequent calls will receive a different \(N\).

---

### Remarks (exam style)
* The syntax matches the usual MAC definition, with the extra public input \(N\).
* Freshness of \(N\) is the only additional requirement; no secrecy of the nonce is needed.
* Correctness is an *information‑theoretic* property – it holds with probability 1 for honest executions, independent of any computational assumption.  Security (unforgeability) is defined separately and relies on the PRF or other underlying primitive.

---

This completes the specification of the syntax and correctness of a nonce‑based MAC scheme.
