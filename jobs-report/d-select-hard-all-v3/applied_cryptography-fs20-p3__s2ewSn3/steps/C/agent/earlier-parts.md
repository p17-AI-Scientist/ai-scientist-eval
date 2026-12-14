# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Applied Cryptography" exam.

# Problem 3 (25 points)

## Problem context

This question is about RSA encryption.

## Question A (4 points)

A public key encryption (PKE) scheme consists of a triple of algorithms (KGen, Enc, Dec). Describe the function of each of these algorithms and explain what is meant by the correctness of a PKE scheme.

## How to submit

Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Problem 3, Question A — Public-Key Encryption (PKE) Scheme

## 1. Description of the Three Algorithms

A **public-key encryption (PKE) scheme** is a triple of polynomial-time algorithms $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$ defined over a message space $\mathcal{M}$, a ciphertext space $\mathcal{C}$, and a key space $\mathcal{K} = \mathcal{K}_{\text{pk}} \times \mathcal{K}_{\text{sk}}$, as follows:

---

### 1.1 Key Generation — $\text{KGen}(1^\lambda)$

**Function:** The key generation algorithm takes a security parameter $\lambda$ (given in unary, i.e., the string $1^\lambda$) as input, and outputs a **public key** $pk$ and a corresponding **secret (private) key** $sk$.

$$\text{KGen}(1^\lambda) \rightarrow (pk, sk)$$

- The **public key** $pk \in \mathcal{K}_{\text{pk}}$ is intended to be publicly available to anyone wishing to encrypt a message.
- The **secret key** $sk \in \mathcal{K}_{\text{sk}}$ must be kept private by the intended recipient.
- The algorithm is probabilistic in general (it may use internal randomness), though for some schemes it is deterministic.

---

### 1.2 Encryption — $\text{Enc}_{pk}(m)$

**Function:** The encryption algorithm takes a **public key** $pk$ and a **plaintext message** $m \in \mathcal{M}$ as inputs, and outputs a **ciphertext** $c \in \mathcal{C}$.

$$\text{Enc}_{pk}(m) \rightarrow c$$

- The algorithm is typically **probabilistic** (i.e., randomized): encrypting the same message $m$ twice with the same public key $pk$ may yield different ciphertexts. This property is essential for achieving security notions such as IND-CPA (indistinguishability under chosen-plaintext attack).
- Any party who knows $pk$ can compute the encryption, which is why public-key encryption is useful in open, untrusted environments.

---

### 1.3 Decryption — $\text{Dec}_{sk}(c)$

**Function:** The decryption algorithm takes a **secret key** $sk$ and a **ciphertext** $c \in \mathcal{C}$ as inputs, and outputs either the original plaintext $m \in \mathcal{M}$ or a special symbol $\bot$ (denoting rejection/decryption failure).

$$\text{Dec}_{sk}(c) \rightarrow m \text{ or } \bot$$

- Only a party possessing the secret key $sk$ can perform decryption.
- The use of $\bot$ allows the scheme to detect malformed or tampered ciphertexts, which can be important for achieving stronger security notions such as IND-CCA2 (indistinguishability under adaptive chosen-ciphertext attack).

---

## 2. Correctness of a PKE Scheme

**Correctness** (also called **validity** or **soundness**) is a fundamental requirement that ensures the PKE scheme actually works as intended. It guarantees that an honest encryption followed by an honest decryption always recovers the original message.

### Formal Definition

A PKE scheme $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$ is **correct** if for every security parameter $\lambda$, and for every pair of messages $m \in \mathcal{M}$, the following holds with probability at least $1 - \text{negl}(\lambda)$ (i.e., with overwhelming probability):

1. **Perfect correctness:**
   $$\Pr\Big[(pk, sk) \xleftarrow{\$} \text{KGen}(1^\lambda);\; c \xleftarrow{\$} \text{Enc}_{pk}(m):\; \text{Dec}_{sk}(c) = m\Big] = 1$$

2. **Statistical correctness:**
   $$\Pr\Big[(pk, sk) \xleftarrow{\$} \text{KGen}(1^\lambda);\; c \xleftarrow{\$} \text{Enc}_{pk}(m):\; \text{Dec}_{sk}(c) = m\Big] \geq 1 - \text{negl}(\lambda)$$

where $\text{negl}(\lambda)$ is a negligible function in $\lambda$, and the probability is taken over the randomness of $\text{KGen}$ and $\text{Enc}$.

### Intuition

In words, correctness means: *if Alice encrypts a message $m$ using Bob's public key $pk$, and Bob then decrypts the resulting ciphertext $c$ using his secret key $sk$, then Bob is guaranteed (or almost guaranteed) to recover $m$.*

Correctness is a **prerequisite** for any useful encryption scheme. A scheme that is perfectly secure but decrypts to the wrong message is useless. In practice, well-known PKE schemes like RSA, ElGamal, and Diffie–Helllman-based constructions satisfy (at least) statistical correctness, and many (e.g., textbook RSA) satisfy perfect correctness.

---

*Note: In the context of RSA specifically, correctness follows from the algebraic properties of modular exponentiation — namely, that if $ed \equiv 1 \pmod{\lambda(n)}$ (or equivalently $\pmod{\phi(n)}$), then $(m^e)^d \equiv m \pmod{n}$ for all $m \in \mathbb{Z}_n$ (for proper padding and when $n$ is square-free, as is the case for RSA).*

## Earlier part 2

## Question B (4 points)

The standard notion of security for a PKE scheme is indistinguishability under chosen ciphertext attack, or IND-CCA for short. Define this security notion in terms of a security game played between a challenger and an adversary, taking care to define what it means for a scheme to be $(q_d, t, \epsilon)$-secure according to this notion. Explain why it is important in practice that a PKE scheme should satisfy the notion.

## How to submit

Write your complete answer to `/app/answers/B.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

# Question B: IND-CCA Security for Public Key Encryption

## 1. The IND-CCA Security Game

Let $\Pi = (\mathsf{Gen}, \mathsf{Enc}, \mathsf{Dec})$ be a public key encryption (PKE) scheme, where:
- $\mathsf{Gen}(1^\lambda) \to (pk, sk)$ generates a public/secret key pair,
- $\mathsf{Enc}(pk, m) \to c$ encrypts a message $m$,
- $\mathsf{Dec}(sk, c) \to m$ decrypts a ciphertext $c$.

The **indistinguishability under chosen ciphertext attack (IND-CCA)** security notion is defined via the following game between a challenger $\mathcal{C}$ and an adversary $\mathcal{A}$, parameterized by a bit $b \in \{0, 1\}$.

### Setup
1. The challenger runs $pk \leftarrow \mathsf{Gen}(1^\lambda)$ and gives the public key $pk$ to the adversary $\mathcal{A}$.

### Phase 1 (Pre-challenge Queries)
2. The adversary $\mathcal{A}$ is given access to a **decryption oracle** $\mathcal{O}_{\mathsf{dec}}(\cdot)$, defined as follows: on input a ciphertext $c$, the oracle returns $\mathsf{Dec}(sk, c)$ (i.e., the plaintext corresponding to $c$). The adversary may submit polynomially many ciphertext queries $c_1, c_2, \dots, c_q$ of its choosing, receiving the corresponding decryptions.

### Challenge
3. The adversary $\mathcal{A}$ outputs two messages $m_0, m_1$ of equal length (i.e., $|m_0| = |m_1|$).
4. The challenger samples a random bit $b \xleftarrow{\$} \{0, 1\}$, computes the challenge ciphertext $c^* = \mathsf{Enc}(pk, m_b)$, and sends $c^*$ to $\mathcal{A}$.

### Phase 2 (Post-challenge Queries)
5. The adversary $\mathcal{A}$ may continue to query the decryption oracle on any ciphertext $c$, **except** $c^*$ itself. The oracle returns $\mathsf{Dec}(sk, c)$ for all $c \neq c^*$.

### Guess
6. The adversary $\mathcal{A}$ outputs a bit $b'$.

### Advantage
The adversary's advantage in the IND-CCA game is defined as:
$$\mathsf{Adv}_{\Pi, \mathcal{A}}^{\mathsf{ind\text{-}cca}}(\lambda) = \left| \Pr[b' = b] - \tfrac{1}{2} \right| = \frac{1}{2} \left| \Pr[b' = 1 \mid b = 1] - \Pr[b' = 1 \mid b = 0] \right|.$$

## 2. Definition of $(q_d, t, \epsilon)$-Security

The PKE scheme $\Pi$ is said to be **$(q_d, t, \epsilon)$-secure under IND-CCA** if for every probabilistic polynomial-time adversary $\mathcal{A}$ that makes at most $q_d$ decryption oracle queries and runs in time at most $t$, the following holds:
$$\mathsf{Adv}_{\Pi, \mathcal{A}}^{\mathsf{ind\text{-}cca}}(\lambda) \leq \epsilon.$$

In words, no efficient adversary making at most $q_d$ decryption queries within time $t$ can distinguish between encryptions of two messages of the adversary's choice with probability better than $\tfrac{1}{2} + \epsilon$, where $\epsilon$ is a negligible function in the security parameter $\lambda$.

### Clarifications:
- **$q_d$**: the maximum number of decryption oracle queries the adversary is allowed to make (across both Phase 1 and Phase 2).
- **$t$**: the maximum running time of the adversary, including the time to process oracle responses.
- **$\epsilon$**: the maximum advantage any adversary within these bounds can achieve. Security requires $\epsilon$ to be negligible (e.g., smaller than $2^{-\lambda/2}$ for sufficiently large $\lambda$).

## 3. Why IND-CCA Is Important in Practice

IND-CPA (indistinguishability under chosen *plaintext* attack) security, which lacks decryption oracle access, is necessary but **insufficient** for practical security. IND-CCA is essential for several critical reasons:

### (a) Protection Against Active Ciphertext Manipulation
In many real-world protocols, an adversary can observe or even influence ciphertexts in transit (e.g., in network communications). A scheme that is only IND-CPA may be vulnerable to **malleability**, where an adversary modifies a ciphertext $c$ to produce a related ciphertext $c'$ such that $\mathsf{Dec}(sk, c')$ is related to $\mathsf{Dec}(sk, c)$. An IND-CCA-secure scheme is non-malleable: altering a ciphertext yields a completely unrelated plaintext (or an invalid one).

### (b) Prevention of Chosen-Ciphertext Attacks (CCA)
CCA attacks exploit the fact that an adversary can submit modified ciphertexts and observe system behavior (e.g., error messages from a protocol, timing differences, or distinguishable decryption-failure responses). A classic example is the **RSA blinding attack**: given a target ciphertext $c = m^e \bmod N$, an adversary computes $c' = s^e \cdot c \bmod N$ for a random $s$, queries a decryption oracle on $c'$ to obtain $m' = s \cdot m \bmod N$, and then recovers $m = m' \cdot s^{-1} \bmod N$. IND-CCA security guarantees that such attacks are infeasible because the adversary cannot learn useful information about the challenge ciphertext through oracle queries.

### (c) Security in Realistic Network Scenarios
In practice, public-key encryption is rarely used in isolation. It is typically embedded in larger protocols (e.g., TLS, SSH, PGP, hybrid encryption systems like OAEP-based key encapsulation). In these settings, an attacker may be able to:
- Submit crafted ciphertexts and observe whether they are accepted or rejected,
- Observe error types returned by the decryption routine,
- Mount adaptive chosen-ciphertext attacks across multiple protocol sessions.

IND-CCA security is designed to handle exactly these scenarios. It was shown by **Fujisaki-Okamoto** and others that IND-CCA-secure encryption is the minimal requirement to construct secure hybrid encryption and key encapsulation mechanisms (KEMs) that remain secure even under active attacks.

### (d) The Goldreich-Reingold-Vadhan Paradigm
The seminal work of Naor and Yung (1990) and Goldwasser and Micali (1984) demonstrated that IND-CPA security is inherently weaker than IND-CCA. Bellare, Desai, Joksimovic, and Pointcheval (2000) formalized the IND-CCA notion and proved that it is strictly stronger. Practical systems that rely only on IND-CPA (such as textbook RSA encryption or ElGamal) are known to be broken in the presence of active adversaries. Thus, IND-CCA is the accepted standard for "real-world" security of PKE schemes.

In summary, IND-CCA security ensures that even an active adversary who can obtain decryptions of arbitrary ciphertexts (except the challenge) cannot gain any information about which of two plaintexts was encrypted. This is the baseline requirement for deploying public-key encryption in any realistic, adversarial environment.
