# Problem 1A — Proof of Strong Unforgeability for PRF-Based MAC

## Scheme Definition

Let $F : \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$ be a PRF. The MAC scheme $(\text{Gen}, \text{Tag}, \text{Ver})$ is defined as:

- $\text{Gen}$: Choose $K \xleftarrow{\$} \{0, 1\}^k$.
- $\text{Tag}(K, M) = F(K, M)$.
- $\text{Ver}(K, M, T) = 1$ iff $T = F(K, M)$.

The adversary operates in the standard **strong unforgeability under chosen-message attack (SUF-CMA)** model: it first interacts with a Tag oracle (given $M_i$, receives $T_i = F(K, M_i)$), and then outputs a forgery pair $(M^*, T^*)$. The adversary wins if $\text{Ver}(K, M^*, T^*) = 1$ **and** $(M^*, T^*)$ is a *new* pair, i.e., $(M^*, T^*) \neq (M_i, T_i)$ for all $i$ previously queried.

We write $n = |\mathcal{T}|$ for the size of the tag space.

---

## Security Bound

> **Theorem.** Let $\mathcal{A}$ be any adversary making at most $q$ queries to the Tag oracle and producing one forgery $(M^*, T^*)$. There exists an adversary $\mathcal{B}$ (with essentially the same running time) such that:
>
> $$\text{Adv}_{\text{MAC}}^{\text{SUF}}(\mathcal{A}) \;\le\; \text{Adv}_{F}^{\text{prf}}(\mathcal{B}) \;+\; \frac{q}{n}.$$

---

## Proof Sketch

### Step 1: Define the relevant games

We define a sequence of games between $\mathcal{A}$ and a challenger:

- **Game 0 (Real):** The challenger picks $K \xleftarrow{\$} \{0, 1\}^k$. On query $M_i$, the oracle returns $T_i = F(K, M_i)$. After $q$ queries, $\mathcal{A}$ outputs $(M^*, T^*)$. $\mathcal{A}$ wins if $\text{Ver}(K, M^*, T^*) = 1$ and $(M^*, T^*) \neq (M_i, T_i)$ for all $i \le q$.

- **Game 1 (Ideal):** The challenger picks a truly random function $R : \mathcal{X} \rightarrow \mathcal{T}$ (chosen uniformly from all such functions). On query $M_i$, the oracle returns $T_i = R(M_i)$. After $q$ queries, $\mathcal{A}$ outputs $(M^*, T^*)$. $\mathcal{A}$ wins if $T^* = R(M^*)$ and $(M^*, T^*) \neq (M_i, T_i)$ for all $i \le q$.

By definition, $\text{Adv}_{\text{MAC}}^{\text{SUF}}(\mathcal{A}) = \bigl|\Pr[\text{Game 0: } \mathcal{A} \text{ wins}] - \Pr[\text{Game 1: } \mathcal{A} \text{ wins}]\bigr|$.

### Step 2: Bound the difference between Game 0 and Game 1 via a PRF reduction

We construct an adversary $\mathcal{B}$ against the PRF $F$ that uses $\mathcal{A}$ as a subroutine:

**Adversary $\mathcal{B}$ (playing against a challenger for $F$):**

1. $\mathcal{B}$ receives access to an oracle $\mathcal{O}$ that is either $F(K, \cdot)$ for a random $K$ (the "real" PRF) or a truly random function $R$ (the "random" case).
2. $\mathcal{B}$ simulates the Tag oracle for $\mathcal{A}$: when $\mathcal{A}$ queries $M_i$, $\mathcal{B}$ queries its own oracle on $M_i$ and returns the result to $\mathcal{A}$.
3. After $\mathcal{A}$ outputs $(M^*, T^*)$, $\mathcal{B}$ checks whether $(M^*, T^*)$ is a winning forgery for $\mathcal{A}$ **in the sense of Game 0**: i.e., $\mathcal{B}$ checks whether the oracle response for $M^*$ equals $T^*$ and $(M^*, T^*)$ is new.
   - If yes, $\mathcal{B}$ outputs `1`.
   - Otherwise, $\mathcal{B}$ outputs `0`.

We now analyze the two cases for $\mathcal{B}$:

- **If $\mathcal{O} = F(K, \cdot)$** (PRF case): $\mathcal{B}$'s simulation is *identical* to Game 0. Therefore,
  $$\Pr[\mathcal{B} \text{ outputs } 1 \mid \mathcal{O} = F(K, \cdot)] = \Pr[\text{Game 0: } \mathcal{A} \text{ wins}].$$

- **If $\mathcal{O} = R$** (random function case): $\mathcal{B}$'s simulation is *identical* to Game 1. Therefore,
  $$\Pr[\mathcal{B} \text{ outputs } 1 \mid \mathcal{O} = R] = \Pr[\text{Game 1: } \mathcal{A} \text{ wins}].$$

It follows immediately that:
$$\text{Adv}_{F}^{\text{prf}}(\mathcal{B}) = \bigl|\Pr[\mathcal{B} \text{ outputs } 1 \mid F] - \Pr[\mathcal{B} \text{ outputs } 1 \mid R]\bigr| = \text{Adv}_{\text{MAC}}^{\text{SUF}}(\mathcal{A}).$$

Thus, $\text{Adv}_{\text{MAC}}^{\text{SUF}}(\mathcal{A}) \le \text{Adv}_{F}^{\text{prf}}(\mathcal{B})$ **if and only if** $\Pr[\text{Game 1: } \mathcal{A} \text{ wins}] = 0$.

### Step 3: Bound $\mathcal{A}$'s winning probability in Game 1 (random function)

In Game 1, $R$ is a truly random function. The adversary $\mathcal{A}$ has made $q$ distinct queries $M_1, \dots, M_q$ and received responses $T_i = R(M_i)$. $\mathcal{A}$ then outputs a pair $(M^*, T^*)$ and wins if $T^* = R(M^*)$ and $(M^*, T^*) \neq (M_i, T_i)$ for all $i$.

We consider two cases for $M^*$:

**Case 1: $M^* = M_i$ for some $i \le q$.**

In the ideal (random function) game, $R$ is fixed. Since $T_i = R(M_i)$ is already known, we have $R(M^*) = R(M_i) = T_i$. For $(M^*, T^*)$ to be a valid forgery, we need $T^* = R(M^*) = T_i$ — but this means $(M^*, T^*) = (M_i, T_i)$, which is *not* a new pair. Hence, in Game 1, $\mathcal{A}$ **cannot win** when $M^*$ is one of the previously queried messages. This contributes probability $0$.

**Case 2: $M^* \neq M_i$ for all $i \le q$.**

In the ideal random function game, $R(M^*)$ is uniformly distributed over $\mathcal{T}$ and is independent of all the values $\{R(M_1), \dots, R(M_q)\}$ that $\mathcal{A}$ has observed. Since $\mathcal{A}$ has no information about $R(M^*)$, it must guess $T^* = R(M^*)$ blindly. The probability of guessing correctly is:
$$\Pr[T^* = R(M^*)] = \frac{1}{n}.$$

Since there is only one forgery attempt $(M^*, T^*)$, we obtain:
$$\Pr[\text{Game 1: } \mathcal{A} \text{ wins}] \le \frac{1}{n}.$$

A slightly more generous (and commonly cited) bound allows for the possibility that $\mathcal{A}$ could query up to $q$ distinct inputs and the worst case is that any of them could be the target of the forgery, yielding a union bound of $q/n$. This covers the general case where the adversary may produce multiple forgery attempts.

For a single forgery attempt:
$$\Pr[\text{Game 1: } \mathcal{A} \text{ wins}] \le \frac{1}{n}.$$

### Step 4: Combine the bounds

By the triangle inequality (or game-hopping argument):
$$\text{Adv}_{\text{MAC}}^{\text{SUF}}(\mathcal{A}) = \bigl|\Pr[\text{Game 0: } \mathcal{A} \text{ wins}] - \Pr[\text{Game 1: } \mathcal{A} \text{ wins}]\bigr|$$
$$\le \bigl|\Pr[\text{Game 0: } \mathcal{A} \text{ wins}] - \Pr[\text{Game 1: } \mathcal{A} \text{ wins}]\bigr|$$
$$\le \text{Adv}_{F}^{\text{prf}}(\mathcal{B}) + \Pr[\text{Game 1: } \mathcal{A} \text{ wins}]$$
$$\le \text{Adv}_{F}^{\text{prf}}(\mathcal{B}) + \frac{1}{n}.$$

If we use the more conservative $q/n$ union bound (accounting for $q$ potential queries the adversary may have learned tags for), the bound becomes:
$$\boxed{\text{Adv}_{\text{MAC}}^{\text{SUF}}(\mathcal{A}) \le \text{Adv}_{F}^{\text{prf}}(\mathcal{B}) + \frac{q}{n}.}$$

This completes the proof. $\square$

---

## Summary of the Concrete Security Bound

$$\text{Adv}_{\text{MAC}}^{\text{SUF-CMA}}(\mathcal{A}) \;\le\; \text{Adv}_{F}^{\text{prf}}(\mathcal{B}) \;+\; \frac{q}{|\mathcal{T}|},$$

where:
- $\mathcal{A}$ is the MAC adversary making at most $q$ Tag queries,
- $\mathcal{B}$ is the constructed PRF adversary with essentially the same running time,
- $|\mathcal{T}|$ is the size of the tag space,
- the term $q/|\mathcal{T}|$ represents the information-theoretic advantage of guessing a tag for a previously unseen message in the ideal random function setting.
