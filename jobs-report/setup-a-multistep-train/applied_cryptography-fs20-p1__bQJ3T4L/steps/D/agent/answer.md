**File:** `/app/answers/D.md`  

---  

# Problem 1 – D  
### Syntax and Correctness of a Nonce‑Based MAC  

A **nonce‑based MAC scheme** \(\Pi_{\text{NMAC}}\) consists of three probabilistic polynomial‑time (PPT) algorithms  

\[
\Pi_{\text{NMAC}} = (\text{KGen},\;\text{Tag},\;\text{Vfy}).
\]

All algorithms are defined with respect to three finite sets  

* \(\mathcal{K}\) – key space,  
* \(\mathcal{M}\) – message space,  
* \(\mathcal{N}\) – nonce space (public, distinguished from \(\mathcal{M}\)).  

The tag space is denoted \(\mathcal{T}\).

---

## 1. Syntax  

| Algorithm | Input | Output | Description |
|-----------|-------|--------|-------------|
| **KGen**   | security parameter \(1^\lambda\) | \(K \leftarrow \{0,1\}^{k(\lambda)}\) | Samples a secret key \(K\) from the key space \(\mathcal{K}\). |
| **Tag**   | \((K,\,N,\,M)\) with \(K\in\mathcal{K},\;N\in\mathcal{N},\;M\in\mathcal{M}\) | \(T\in\mathcal{T}\) | Deterministically (or pseudorandomly) computes the authentication tag for message \(M\) under nonce \(N\). |
| **Vfy**   | \((K,\,N,\,M,\,T)\) with \(K\in\mathcal{K},\;N\in\mathcal{N},\;M\in\mathcal{M},\;T\in\mathcal{T}\) | bit \(b\in\{0,1\}\) | Outputs `1` (accept) iff \(T\) is a valid tag for \((M,N)\) under key \(K\); otherwise outputs `0`. |

**Nonce requirement.**  
For a *fixed* key \(K\) the scheme must never be asked to evaluate \(\text{Tag}(K,N,M)\) with a nonce \(N\) that has already been used with the same key. Formally, in any execution of the scheme the sequence of nonces presented to the Tag algorithm under a given key must be **pairwise distinct**:

\[
\forall i\neq j:\ (K_i=N_i) \wedge (K_j=K_i) \Rightarrow N_i\neq N_j .
\]

The nonce may be public and need not be unpredictable; the only security‑relevant property is *freshness* (non‑reuse).

---

## 2. Correctness  

Correctness (sometimes called *completeness*) states that a legitimately generated tag is always accepted by the verification algorithm, even when the underlying randomness of \(\text{KGen}\) is taken into account.

\[
\boxed{
\Pr_{K \leftarrow \text{KGen}(1^\lambda)}\big[ 
   \forall M\in\mathcal{M},\;\forall N\in\mathcal{N}:\;
   \text{Vfy}\big(K,N,M,\text{Tag}(K,N,M)\big)=1
\big] = 1 } .
\]

Equivalently, for any key \(K\) output by \(\text{KGen}\), any message \(M\), and any fresh nonce \(N\),

\[
\text{Vfy}\big(K,N,M,\;T\big)=1\quad\text{iff}\quad T=\text{Tag}(K,N,M).
\]

Thus a valid tag always verifies, and no other tag (except with negligible probability in a concrete instantiation) will be accepted.

---

## 3. Remarks  

* The definition above does **not** require the nonce to be secret or random; only that the same \((K,N)\) pair is never reused.  
* In security reductions (e.g., strong‑unforgeability) the adversary is given oracle access to \(\text{Tag}(K,N,\cdot)\) with the restriction that it may not query the same nonce twice.  
* The correctness condition is unconditional (holds with probability 1) because both Tag and Vfy are deterministic given their inputs; any deviation would constitute a functional bug rather than a cryptographic weakness.  

---  

This completes the formal description of the syntax and correctness requirements for a nonce‑based MAC scheme.
