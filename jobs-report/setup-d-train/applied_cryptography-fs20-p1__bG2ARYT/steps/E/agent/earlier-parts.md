# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Applied Cryptography" exam.

# Problem 1 (25 points)

## Problem context

This question is about PRFs and nonce-based MAC algorithms.

## Question A (6 points)

One can construct a MAC scheme from a PRF $F : \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$ by defining the Tag algorithm as follows: for $K \in \{0, 1\}^k$ and $M \in \mathcal{X}$, define $\text{Tag}(K, M) = F(K, M)$. Give a sketch proof that the resulting scheme is strongly unforgeable, stating a concrete security bound on the advantage of a MAC adversary $A$ in terms of the PRF advantage of a related adversary $B$. (You may use a security model in which the MAC adversary does not have access to a verification oracle.)

## How to submit

Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Problem 1 – Question A

**MAC construction**

- PRF: \(F : \{0,1\}^k \times \mathcal{X} \rightarrow \mathcal{T}\)
- Key generation: choose \(K \gets \{0,1\}^k\)
- Tag algorithm: \(\text{Tag}(K,M) = F(K,M)\)
- Verification: accept iff the supplied tag equals \(F(K,M)\).

---

## Sketch of strong unforgeability proof

We prove that any MAC adversary \(\mathcal A\) that makes at most \(q\) tag queries and outputs a forged pair \((M^*,T^*)\) with \(T^* = \text{Tag}(K,M^*)\) and \(M^*\) not equal to any queried message, can be turned into a PRF distinguisher \(\mathcal B\) with roughly the same advantage.

### Games

| Game | Description |
|------|-------------|
| **G0** (Real MAC) | The challenger samples a random key \(K\) and answers each tag query of \(\mathcal A\) with \(F(K,\cdot)\).  The forgery is accepted if \(T^* = F(K,M^*)\) and \(M^*\) was never queried. |
| **G1** (PRF‑random) | The challenger samples a truly random function \(R : \mathcal{X} \rightarrow \mathcal{T}\) and answers each tag query with \(R(\cdot)\).  The forgery is accepted if \(T^* = R(M^*)\) and \(M^*\) was never queried. |

The only difference between the games is the oracle used for tag generation.

### Relating the games to the PRF advantage

Define a PRF adversary \(\mathcal B\) that interacts with its own oracle \(\mathcal O\) (either \(F(K,\cdot)\) or a random function).  \(\mathcal B\) simulates the MAC game for \(\mathcal A\) as follows:

1. When \(\mathcal A\) issues a tag query on \(M\), \(\mathcal B\) returns \(\mathcal O(M)\).
2. After \(\mathcal A\) outputs a candidate forgery \((M^*,T^*)\), \(\mathcal B\) checks whether \(M^*
   \) was never queried and whether \(T^* = \mathcal O(M^*)\).  If both hold, \(\mathcal B\) outputs **1** (guess that its oracle is the PRF); otherwise it outputs **0**.

It is straightforward to see that:
- If \(\mathcal O = F(K,\cdot)\) (the PRF case), the view of \(\mathcal A\) is exactly that of Game G0, so \(\Pr[\mathcal B\text{ outputs }1 \,|\, \mathcal O=F] = \Pr[\mathcal A\text{ forges in G0}] = \text{Adv}^{\text{SUF-CMA}}_{\mathcal A}\).
- If \(\mathcal O\) is a truly random function, the view corresponds to Game G1.  Because \(R\) is random and independent of the messages, the probability that \(\mathcal A\) outputs a valid forgery is at most the probability of guessing the correct tag for a fresh message, i.e. \(1/|\mathcal{T}|\).  Hence
  \[\Pr[\mathcal B\text{ outputs }1 \,|\, \mathcal O=R] \le \frac{1}{|\mathcal{T}|}.\]

Therefore the distinguishing advantage of \(\mathcal B\) is
\[\text{Adv}^{\text{PRF}}_{\mathcal B} = \big|\Pr[\mathcal B=1 \,|\, F]\ -\ \Pr[\mathcal B=1 \,|\, R]\big|
   = \text{Adv}^{\text{SUF-CMA}}_{\mathcal A} - \frac{1}{|\mathcal{T}|}.
\]
Re‑arranging gives a concrete security bound for the MAC adversary:
\[
\text{Adv}^{\text{SUF-CMA}}_{\mathcal A}
   \le \text{Adv}^{\text{PRF}}_{\mathcal B} + \frac{1}{|\mathcal{T}|}.
\]
The extra term \(1/|\mathcal{T}|\) is negligible for any reasonable tag space (e.g., \(|\mathcal{T}| = 2^{n}\) with \(n \ge 128\)).

---

## Concrete security statement

Let \(\mathcal A\) be any (adaptive) MAC adversary that makes at most \(q\) queries to the Tag oracle and outputs a forgery with success probability \(\epsilon\).  Construct \(\mathcal B\) as above.  Then
\[
\epsilon \;\le\; \text{Adv}^{\text{PRF}}_{\mathcal B}(q) \;+\; \frac{1}{|\mathcal{T}|}.
\]
Thus, the MAC scheme is **strongly unforgeable** under the assumption that \(F\) is a secure PRF; the reduction loss is at most the size of the tag space.

---

*The proof follows the standard PRF‑to‑MAC reduction (see, e.g., Bellare‑Rogaway 1995).  No verification oracle is used, which matches the exam’s model.*

## Earlier part 3

## Question C (2 points)

Explain, in the context of cryptography, what a nonce is and why it can be attractive to developers to use nonce-based schemes.

## How to submit

Write your complete answer to `/app/answers/C.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 3

# Question C – Nonce in Cryptography

## What is a nonce?
A **nonce** (number used **once**) is a value that is used only a single time in a cryptographic protocol.  It is typically a random or pseudo‑random integer, a timestamp, or a counter that is concatenated with other data before applying a cryptographic primitive (e.g., a hash, MAC, encryption).  The essential property is **uniqueness** for each execution of the protocol; the value must never be reused with the same key and the same associated data.

Formally, let \(K\) be a secret key and \(M\) be a message.  A nonce \(N\) is incorporated as:
```
C = Encrypt_K(N ∥ M)   // or
T = MAC_K(N ∥ M)
```
where "\(∥\)" denotes concatenation.  The security definitions of many schemes (e.g., IND‑CPA encryption, strong unforgeability of MACs) assume that each \(N\) is distinct for a given key.

## Why are nonce‑based schemes attractive to developers?

1. **Simplicity of Design** –
   Adding a nonce often turns a *static* primitive into a *stateful* one without changing the underlying algorithm.  For example, a deterministic block cipher can be made semantically secure by encrypting with a fresh random IV (which acts as a nonce).  Developers can reuse existing, well‑tested libraries and only need to generate a unique value.

2. **Replay‑Attack Prevention** –
   Many attacks replay previously observed ciphertexts or MACs.  If a fresh nonce is required for each operation, a replay will be rejected because the same \(N\) would have already been used with that key.

3. **Stateless Server Implementation** –
   When a nonce is generated by the client (e.g., a random 128‑bit number) the server does not need to keep per‑session state; it can simply verify that the nonce has not been seen before, or rely on its randomness to make collisions negligible.  This reduces complexity and memory usage.

4. **Performance – No Heavy Randomness Needed** –
   A nonce can be a simple counter or timestamp, which is cheap to produce compared with generating a full‑length random IV each time.  For high‑throughput systems (e.g., networking stacks), this efficiency is valuable.

5. **Clear Security Auditing** –
   The requirement "nonce must be unique" is concrete and can be checked automatically (e.g., via static analysis tools).  This gives developers a tangible property to verify, rather than vague notions of “randomness”.

6. **Compatibility with Standards** –
   Many protocols (TLS, IPsec, JWT, etc.) explicitly prescribe nonce usage.  Implementers can follow the standards and be confident that they meet the security proofs associated with those protocols.

### Bottom line
A nonce is a one‑time value that guarantees freshness and uniqueness in cryptographic operations.  By introducing a nonce, developers obtain replay protection, can keep implementations stateless, gain performance benefits, and align with well‑studied security proofs—all of which make nonce‑based schemes both **practical** and **secure** when used correctly.

## Earlier part 4

## Question D (4 points)

Define the syntax and correctness of a nonce-based MAC scheme in terms of its constituent algorithms (KGen, Tag, Vfy).

## How to submit

Write your complete answer to `/app/answers/D.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 4

# Question D – Syntax and Correctness of a Nonce‑Based MAC Scheme

A **nonce‑based Message Authentication Code (MAC)** is a three‑algorithm family
\((\mathsf{KGen},\,\mathsf{Tag},\,\mathsf{Vfy})\) that operates on a secret key, a
fresh nonce, a message, and (for verification) a tag.  The syntax specifies the
exact type of each input and output; the correctness property states that a tag
generated by an honest party is always accepted by the verification algorithm.

---

## Syntax

A nonce‑based MAC scheme is a tuple
\[\mathcal{M}= (\mathsf{KGen},\,\mathsf{Tag},\,\mathsf{Vfy})\]
with the following algorithms:

1. **Key Generation**
   ```
   K ← \mathsf{KGen}(1^\lambda)
   ```
   *Input*: a security parameter \(\lambda\) (typically expressed as a unary
   string).  *Output*: a secret key \(K\) drawn from a key space \(\mathcal{K}\).

2. **Tag Generation**
   ```
   T ← \mathsf{Tag}(K, N, M)
   ```
   *Inputs*:
   - \(K \in \mathcal{K}\) – the secret key.
   - \(N \in \mathcal{N}\) – a **nonce** (number used once).  The nonce must be
     unique for every invocation of \(\mathsf{Tag}\) under the same key.
   - \(M \in \{0,1\}^*\) – the message to be authenticated.
   *Output*: a tag \(T \in \mathcal{T}\) (bit‑string of length determined by the
   scheme).

3. **Verification**
   ```
   b ← \mathsf{Vfy}(K, N, M, T)
   ```
   *Inputs*: the same key \(K\), nonce \(N\), message \(M\) and a candidate tag
   \(T\).
   *Output*: a Boolean value \(b\in\{\text{accept},\text{reject}\}\).  The
   algorithm returns **accept** if and only if \(T\) is a valid tag for the
   triple \((K,N,M)\).

The domain and range of each algorithm are therefore:

- \(\mathsf{KGen}: \{0,1\}^* \to \mathcal{K}\)
- \(\mathsf{Tag}: \mathcal{K}\times\mathcal{N}\times\{0,1\}^* \to \mathcal{T}\)
- \(\mathsf{Vfy}: \mathcal{K}\times\mathcal{N}\times\{0,1\}^*\times\mathcal{T}\to\{\text{accept},\text{reject}\}\)

The **nonce space** \(\mathcal{N}\) is typically \(\{0,1\}^{\ell}\) for some
fixed length \(\ell\) (e.g., 96 or 128 bits).  Uniqueness is a **usage rule**
(e.g., a counter or a random value with negligible collision probability) that
must be respected by any honest implementation.

---

## Correctness

A nonce‑based MAC scheme is *correct* if every honestly generated tag is always
accepted by the verification algorithm.  Formally, for every security
parameter \(\lambda\), for every key \(K \leftarrow \mathsf{KGen}(1^\lambda)\),
for every nonce \(N \in \mathcal{N}\) and for every message \(M \in \{0,1\}^*\),

\[
\mathsf{Vfy}\big(K, N, M, \mathsf{Tag}(K, N, M)\big) = \text{accept}.
\]

Equivalently, the following probability is 1 (over the randomness of \(\mathsf{KGen}
\) and any internal randomness of \(\mathsf{Tag}\)):

\[
\Pr\big[\mathsf{Vfy}(K,N,M,\mathsf{Tag}(K,N,M)) = \text{accept}\big] = 1.
\]

The correctness definition **does not** require the scheme to be secure; it
only guarantees functional soundness when the same nonce is used on both sides.
If a different nonce \(N'\neq N\) is supplied, verification must reject (except
in pathological schemes where the tag does not depend on the nonce, which would
violate the intended *nonce‑binding* property).

---

## Remarks on the Role of the Nonce

- The nonce binds the tag to a particular execution of the protocol.  Re‑using
  \(N\) with the same key and a different message would allow an adversary to
  mount forgery attacks (e.g., replay or substitution).  Hence the uniqueness
  requirement is part of the *scheme description* even though it is not encoded
  in the algorithmic interface.
- In security definitions (e.g., *strong unforgeability under chosen‑message
  attacks with nonce reuse protection*), the challenger is prohibited from
  repeating a previously used \((N,M)\) pair under the same key.

---

### Summary

A nonce‑based MAC is completely described by the three algorithms
\(\mathsf{KGen},\mathsf{Tag},\mathsf{Vfy}\) together with the nonce‑uniqueness
rule.  Correctness mandates that for any key, any fresh nonce, and any message,
the verification algorithm accepts the tag that the tagging algorithm
produced for the same inputs.
