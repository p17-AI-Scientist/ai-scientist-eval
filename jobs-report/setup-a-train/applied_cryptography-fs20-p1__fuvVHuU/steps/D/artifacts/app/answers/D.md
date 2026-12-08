# Problem 1D: Syntax and correctness of a nonce-based MAC

A **nonce-based MAC scheme** consists of three algorithms
\[
(\mathsf{KGen},\mathsf{Tag},\mathsf{Vfy})
\]
together with non-empty sets
\[
\mathcal K,\qquad \mathcal N,\qquad \mathcal M,\qquad \mathcal T,
\]
called the key space, nonce space, message space, and tag space, respectively.

## Syntax

1. **Key generation:**  
   \[
   \mathsf{KGen}:\ \varnothing \to \mathcal K
   \]
   is a probabilistic algorithm that outputs a key
   \[
   K\leftarrow \mathsf{KGen}.
   \]
   In the standard symmetric setting, \(K\) is sampled from \(\mathcal K\) according to some specified distribution, often uniformly at random.

2. **Tagging:**  
   \[
   \mathsf{Tag}:\ \mathcal K\times \mathcal N\times \mathcal M \to \mathcal T
   \]
   is an algorithm that takes a key \(K\in\mathcal K\), a nonce \(N\in\mathcal N\), and a message \(M\in\mathcal M\), and outputs a tag
   \[
   T\leftarrow \mathsf{Tag}(K,N,M)\in\mathcal T.
   \]
   In the usual nonce-based MAC syntax, \(\mathsf{Tag}\) is deterministic; if desired, one may allow it to be randomized, but deterministic tagging is standard.

3. **Verification:**  
   \[
   \mathsf{Vfy}:\ \mathcal K\times \mathcal N\times \mathcal M\times \mathcal T \to \{0,1\}
   \]
   is a deterministic algorithm that takes \((K,N,M,T)\) and outputs
   \[
   \mathsf{Vfy}(K,N,M,T)\in\{0,1\},
   \]
   where \(1\) means “accept” and \(0\) means “reject.”

The nonce \(N\) is a public value and is not secret. Its security role is to be used at most once for a given key in the intended security model; the syntax itself does not enforce uniqueness, but correctness is defined for all nonces.

## Correctness

The scheme is **correct** if every tag produced by \(\mathsf{Tag}\) is accepted by \(\mathsf{Vfy}\). That is, for all keys \(K\in\mathcal K\), all nonces \(N\in\mathcal N\), and all messages \(M\in\mathcal M\),
\[
\mathsf{Vfy}\bigl(K,N,M,\mathsf{Tag}(K,N,M)\bigr)=1.
\]
Equivalently,
\[
\Pr\!\left[
\mathsf{Vfy}\bigl(K,N,M,\mathsf{Tag}(K,N,M)\bigr)=1
\right]=1
\]
for \(K\leftarrow\mathsf{KGen}\) and for all \(N\in\mathcal N\), \(M\in\mathcal M\). If \(\mathsf{Tag}\) is deterministic, this simply means
\[
\mathsf{Vfy}(K,N,M,T)=1
\quad\text{whenever}\quad
T=\mathsf{Tag}(K,N,M).
\]

A stronger, exact correctness condition often used in definitions is that verification accepts **only** the correctly generated tag, i.e.
\[
\mathsf{Vfy}(K,N,M,T)=1
\iff
T=\mathsf{Tag}(K,N,M)
\]
for all \(K,N,M,T\), when \(\mathsf{Tag}\) is deterministic. This is the canonical correctness condition for a deterministic MAC.

Thus a nonce-based MAC is syntactically a MAC whose tagging and verification algorithms additionally take a nonce \(N\in\mathcal N\), and it is correct when honestly generated tags are always accepted.
