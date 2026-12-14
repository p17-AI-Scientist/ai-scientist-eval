The problem asks for definitions of IND-CPA security and INT-CTXT security for Authenticated Encryption (AE) schemes.
I need to provide definitions for both notions, define the adversary's advantage for each, and state what it means for an AE scheme to be secure in terms of the adversary's resources.
I should write this in Markdown, suitable for `/app/answers/A.md`.

Let's recall the standard definitions of IND-CPA and INT-CTXT for symmetric encryption (or AE schemes).
AE schemes usually consist of a key generation algorithm Gen, an encryption algorithm Enc, and a decryption algorithm Dec.
The ciphertext is $C = \text{Enc}(K, M)$, and decryption returns $M = \text{Dec}(K, C)$ or a failure symbol $\perp$.

IND-CPA (Indistinguishability under Chosen Plaintext Attack):
- The adversary $\mathcal{A}$ has access to an encryption oracle $\text{Enc}(K, \cdot)$.
- The adversary outputs two equal-length messages $M_0, M_1$.
- A challenge bit $b \in \{0, 1\}$ is chosen uniformly at random.
- The challenge ciphertext $C^* = \text{Enc}(K, M_b)$ is returned to $\mathcal{A}$.
- $\mathcal{A}$ outputs a guess $b'$.
- The advantage is $\text{Adv}_{\text{AE}}^{\text{ind-cpa}}(\mathcal{A}) = |\Pr[b' = b] - 1/2| \times 2$ or just $|2\Pr[b'=b] - 1|$. Sometimes defined as $\Pr[b'=b] - 1/2$. I'll use the standard $| \Pr[\text{Exp}_0 = 1] - \Pr[\text{Exp}_1 = 1] |$.
- Resources: time $t$, number of encryption queries $q_e$, total query length $\sigma$, number of bits.

INT-CTXT (Integrity of Ciphertexts):
- Also known as strong or weak integrity depending on whether the adversary can query the decryption oracle before seeing the challenge ciphertext, etc. Usually, INT-CTXT allows decryption queries but the adversary wins if it produces a valid ciphertext that was not output by the encryption oracle (replay of an exact ciphertext might or might not count, but typically we distinguish INT-CTXT and INT-PXT. I'll stick to the standard definition where the adversary has access to encryption and decryption oracles, outputs a ciphertext $C$, and wins if $\text{Dec}(K, C) \neq \perp$ and $C$ was not previously returned by the encryption oracle. Actually, the standard Bellare-Rogaway definition of INT-CTXT gives the adversary encryption oracle access, and the adversary outputs a ciphertext $C$. The adversary wins if $\text{Dec}(K, C) \neq \perp$. To prevent trivial wins by asking the encryption oracle for $M$ and submitting $C$, we require $C$ to be a *new* ciphertext (not previously returned by the encryption oracle). Some definitions also allow decryption queries, but INT-CTXT usually just has encryption oracle. Wait, Bellare-Rogaway 1996 defines INT-CTXT with an encryption oracle, and the adversary wins if it outputs a valid ciphertext that it didn't get from the oracle. I'll define it clearly.)
- Let's use the Bellare-Namprempre or standard definition:
  Experiment $\text{Exp}_{\text{AE}}^{\text{int-ctxt}}(\mathcal{A})$:
  - $K \leftarrow \text{Gen}(1^\lambda)$
  - $\mathcal{A}$ has access to $\text{Enc}(K, \cdot)$.
  - $\mathcal{A}$ outputs a ciphertext $C$.
  - $\mathcal{A}$ wins if $\text{Dec}(K, C) \neq \perp$ and $C \notin \mathcal{Q}_{\text{enc}}$ (where $\mathcal{Q}_{\text{enc}}$ is the set of ciphertexts returned by the encryption oracle).
  - Advantage: $\text{Adv}_{\text{AE}}^{\text{int-ctxt}}(\mathcal{A}) = \Pr[\mathcal{A} \text{ wins}]$.
- Resources: time $t$, number of encryption queries $q_e$, total query length $\sigma$, number of bits.

Wait, the prompt says "Security for AE schemes is defined in terms of the combination of two security notions: IND-CPA and INT-CTXT. Give definitions of these two security notions... state what it means for an AE scheme to be secure in terms of the resources consumed by the adversary."

I will write out the definitions formally.

For IND-CPA:
Let $\Pi = (\text{Gen}, \text{Enc}, \text{Dec})$ be a symmetric encryption scheme (or AE scheme).
The IND-CPA experiment $\text{Exp}_{\Pi}^{\text{ind-cpa}}(\mathcal{A})$ proceeds as follows:
1. $K \leftarrow \text{Gen}(1^\lambda)$.
2. $\mathcal{A}$ is given access to an encryption oracle $\text{Enc}(K, \cdot)$. $\mathcal{A}$ may issue queries $M_1, \dots, M_q$ and receive $C_i = \text{Enc}(K, M_i)$.
3. $\mathcal{A}$ outputs two equal-length messages $M_0, M_1$.
4. A bit $b \leftarrow \{0, 1\}$ is chosen uniformly at random.
5. The challenge ciphertext $C^* = \text{Enc}(K, M_b)$ is computed and given to $\mathcal{A}$.
6. $\mathcal{A}$ continues to have access to $\text{Enc}(K, \cdot)$ (or not, CPA means chosen plaintext, usually allowed both before and after, but for symmetric encryption it doesn't matter since no secret is revealed, but standard is before or after. I'll say "may issue queries").
7. $\mathcal{A}$ outputs a bit $b'$.
8. $\text{Exp}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = 1$ if $b' = b$, and $0$ otherwise.
The advantage of $\mathcal{A}$ against $\Pi$ in the IND-CPA game is:
$\text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = | \Pr[\text{Exp}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = 1 \mid b=0] - \Pr[\text{Exp}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = 1 \mid b=1] |$
Alternatively, $\text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = | 2\Pr[b' = b] - 1 |$.
An AE scheme is IND-CPA secure if for all probabilistic polynomial-time (PPT) adversaries $\mathcal{A}$, $\text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A})$ is negligible in the security parameter $\lambda$.
Resources: runtime $t$, number of encryption queries $q_e$, total length of queries $\sigma$. The advantage should be negligible as a function of these resources.

For INT-CTXT:
The INT-CTXT experiment $\text{Exp}_{\Pi}^{\text{int-ctxt}}(\mathcal{A})$ proceeds as follows:
1. $K \leftarrow \text{Gen}(1^\lambda)$.
2. $\mathcal{A}$ is given access to an encryption oracle $\text{Enc}(K, \cdot)$. $\mathcal{A}$ may query it with messages $M_1, \dots, M_{q_e}$ and receives corresponding ciphertexts $C_1, \dots, C_{q_e}$.
3. $\mathcal{A}$ outputs a candidate ciphertext $C$.
4. $\mathcal{A}$ wins if $\text{Dec}(K, C) \neq \perp$ and $C \notin \{C_1, \dots, C_{q_e}\}$.
5. $\text{Exp}_{\Pi}^{\text{int-ctxt}}(\mathcal{A}) = 1$ if $\mathcal{A}$ wins, and $0$ otherwise.
The advantage of $\mathcal{A}$ against $\Pi$ in the INT-CTXT game is:
$\text{Adv}_{\Pi}^{\text{int-ctxt}}(\mathcal{A}) = \Pr[\text{Exp}_{\Pi}^{\text{int-ctxt}}(\mathcal{A}) = 1]$.
An AE scheme is INT-CTXT secure if for all PPT adversaries $\mathcal{A}$, $\text{Adv}_{\Pi}^{\text{int-ctxt}}(\mathcal{A})$ is negligible in $\lambda$.
Resources: runtime $t$, number of encryption queries $q_e$, total query length $\sigma$.

Wait, the prompt asks for "definitions of these two security notions, using diagrams to illustrate your answer if you wish." I can describe the diagram or just write the formal experiment. I'll write the formal experiment clearly. I can also mention that diagrams are standard left/right or random/oracle games.

Let's refine the definitions to be very precise and academic.

**IND-CPA Security:**
Let $\Pi = (\text{Gen}, \text{Enc}, \text{Dec})$ be a symmetric encryption scheme.
The IND-CPA experiment $\text{Exp}_{\Pi}^{\text{ind-cpa}}(\mathcal{A})$ is defined as:
1. $K \leftarrow \text{Gen}(1^\lambda)$.
2. Adversary $\mathcal{A}$ is given access to an encryption oracle $\mathcal{O}_{\text{enc}}(\cdot) = \text{Enc}(K, \cdot)$. $\mathcal{A}$ makes a sequence of queries $M_1, \dots, M_{q_e}$ and receives $C_i = \text{Enc}(K, M_i)$.
3. $\mathcal{A}$ outputs two messages $M_0, M_1$ of equal length.
4. A challenge bit $b \leftarrow \{0,1\}$ is chosen uniformly at random.
5. The challenge ciphertext $C^* = \text{Enc}(K, M_b)$ is returned to $\mathcal{A}$.
6. $\mathcal{A}$ may continue to make queries to $\mathcal{O}_{\text{enc}}(\cdot)$.
7. $\mathcal{A}$ outputs a bit $b'$.
8. The experiment outputs $1$ if $b' = b$, and $0$ otherwise.

The IND-CPA advantage of $\mathcal{A}$ is:
$\text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = \left| \Pr[\text{Exp}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = 1 \mid b=0] - \Pr[\text{Exp}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = 1 \mid b=1] \right|$
Alternatively, $\text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = \left| 2\Pr[b'=b] - 1 \right|$.

**INT-CTXT Security:**
The INT-CTXT experiment $\text{Exp}_{\Pi}^{\text{int-ctxt}}(\mathcal{A})$ is defined as:
1. $K \leftarrow \text{Gen}(1^\lambda)$.
2. Adversary $\mathcal{A}$ is given access to an encryption oracle $\mathcal{O}_{\text{enc}}(\cdot) = \text{Enc}(K, \cdot)$. $\mathcal{A}$ makes queries $M_1, \dots, M_{q_e}$ and receives $C_i = \text{Enc}(K, M_i)$. Let $\mathcal{C}_{\text{known}} = \{C_1, \dots, C_{q_e}\}$.
3. $\mathcal{A}$ outputs a candidate ciphertext $C$.
4. $\mathcal{A}$ wins if $\text{Dec}(K, C) \neq \perp$ and $C \notin \mathcal{C}_{\text{known}}$.
5. The experiment outputs $1$ if $\mathcal{A}$ wins, and $0$ otherwise.

The INT-CTXT advantage of $\mathcal{A}$ is:
$\text{Adv}_{\Pi}^{\text{int-ctxt}}(\mathcal{A}) = \Pr[\text{Exp}_{\Pi}^{\text{int-ctxt}}(\mathcal{A}) = 1]$.

**Security Definition:**
An AE scheme $\Pi$ is said to be IND-CPA secure (respectively, INT-CTXT secure) if for every probabilistic polynomial-time adversary $\mathcal{A}$ running in time $t$, making at most $q_e$ encryption queries with a total length of at most $\sigma$ bits, the advantage $\text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A})$ (respectively, $\text{Adv}_{\Pi}^{\text{int-ctxt}}(\mathcal{A})$) is a negligible function in the security parameter $\lambda$.

Wait, the prompt says "Security for AE schemes is defined in terms of the combination of two security notions: indistinguishability under chosen plaintext attacks (IND-CPA security) and integrity of ciphertexts (INT-CTXT security)."
It asks to "Give definitions of these two security notions... In each case, define the adversary’s advantage, and state what it means for an AE scheme to be secure in terms of the resources consumed by the adversary."

I should make sure I address "what it means for an AE scheme to be secure in terms of the resources consumed by the adversary."
This means I need to state that the advantage is negligible for all adversaries whose runtime, number of queries, and total query length are bounded by some polynomial in $\lambda$.

Let's structure the answer clearly.

**Answer Structure:**
- **IND-CPA Security**
  - Formal Experiment definition
  - Advantage definition
- **INT-CTXT Security**
  - Formal Experiment definition
  - Advantage definition
- **Security of AE Schemes**
  - State that an AE scheme is secure if it satisfies both notions.
  - Specify the resources: adversary running time $t$, number of encryption queries $q_e$, and total length of all queries $\sigma$ must be polynomial in the security parameter $\lambda$, and the advantages must be negligible functions of $\lambda$ over all such adversaries.

I will write it out carefully. I'll use standard cryptographic notation.
I can also add a brief diagram description if needed, but formal definition is sufficient and rigorous. The prompt says "using diagrams to illustrate your answer if you wish", so it's optional. I'll stick to formal games as they are standard in written exams.

Let's double check the exact wording for INT-CTXT. Sometimes INT-CTXT allows decryption queries. The Bellare-Rogaway definition of integrity (INT-CTXT) only gives the adversary the encryption oracle. The adversary outputs a ciphertext and wins if it decrypts to something other than $\perp$ and wasn't output by the encryption oracle. This is the standard "weak" integrity. Strong integrity (INT-SALT or INT-CTXT with decryption oracle) is different. I will stick to the standard INT-CTXT with only encryption oracle, as it's the most common baseline. I'll explicitly mention the set of previously seen ciphertexts to prevent trivial wins.

Resources consumed by the adversary:
- Running time $t$
- Number of encryption queries $q_e$
- Total length of queries $\sigma$ (in bits)
- Possibly the number of bits of advantage, but usually just the above.
I will state that for an AE scheme to be secure, the advantages must be negligible for all adversaries with polynomially bounded $t$, $q_e$, and $\sigma$ in the security parameter $\lambda$.

Let's draft the response.

```markdown
## IND-CPA Security

Let $\Pi = (\text{Gen}, \text{Enc}, \text{Dec})$ be a symmetric encryption scheme. The IND-CPA experiment $\text{Exp}_{\Pi}^{\text{ind-cpa}}(\mathcal{A})$ between a challenger and an adversary $\mathcal{A}$ proceeds as follows:

1. **Key Generation:** $K \leftarrow \text{Gen}(1^\lambda)$.
2. **Encryption Oracle:** $\mathcal{A}$ is given access to an encryption oracle $\mathcal{O}_{\text{enc}}(M) = \text{Enc}(K, M)$. $\mathcal{A}$ may issue adaptive queries $M_1, M_2, \dots, M_{q_e}$ and receives the corresponding ciphertexts $C_i = \mathcal{O}_{\text{enc}}(M_i)$.
3. **Challenge:** $\mathcal{A}$ outputs two messages $M_0, M_1$ of equal length. The challenger chooses a uniform bit $b \in \{0, 1\}$, computes the challenge ciphertext $C^* = \text{Enc}(K, M_b)$, and sends $C^*$ to $\mathcal{A}$.
4. **Guess:** $\mathcal{A}$ may continue to query $\mathcal{O}_{\text{enc}}(\cdot)$ and eventually outputs a bit $b'$.
5. **Output:** The experiment outputs $1$ if $b' = b$, and $0$ otherwise.

**Advantage:** The IND-CPA advantage of $\mathcal{A}$ against $\Pi$ is defined as:
$$ \text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = \left| \Pr[\text{Exp}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = 1 \mid b=0] - \Pr[\text{Exp}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = 1 \mid b=1] \right| $$
Equivalently, $\text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = \left| 2\Pr[b' = b] - 1 \right|$.

## INT-CTXT Security

The INT-CTXT (Integrity of Ciphertexts) experiment $\text{Exp}_{\Pi}^{\text{int-ctxt}}(\mathcal{A})$ proceeds as follows:

1. **Key Generation:** $K \leftarrow \text{Gen}(1^\lambda)$.
2. **Encryption Oracle:** $\mathcal{A}$ is given access to an encryption oracle $\mathcal{O}_{\text{enc}}(M) = \text{Enc}(K, M)$. $\mathcal{A}$ makes queries $M_1, \dots, M_{q_e}$ and receives ciphertexts $C_1, \dots, C_{q_e}$. Let $\mathcal{C}_{\text{seen}} = \{C_1, \dots, C_{q_e}\}$ be the set of all ciphertexts output by the oracle.
3. **Forgery:** $\mathcal{A}$ outputs a candidate ciphertext $C$.
4. **Win Condition:** $\mathcal{A}$ wins if $\text{Dec}(K, C) \neq \perp$ (i.e., the ciphertext is valid) and $C \notin \mathcal{C}_{\text{seen}}$ (i.e., it is a new, unqueried ciphertext).
5. **Output:** The experiment outputs $1$ if $\mathcal{A}$ wins, and $0$ otherwise.

**Advantage:** The INT-CTXT advantage of $\mathcal{A}$ against $\Pi$ is defined as the probability that $\mathcal{A}$ wins:
$$ \text{Adv}_{\Pi}^{\text{int-ctxt}}(\mathcal{A}) = \Pr[\text{Exp}_{\Pi}^{\text{int-ctxt}}(\mathcal{A}) = 1] $$

## Security of an AE Scheme in Terms of Resources

An Authenticated Encryption scheme $\Pi$ is considered **IND-CPA secure** (respectively, **INT-CTXT secure**) if for every probabilistic polynomial-time (PPT) adversary $\mathcal{A}$, the advantage $\text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A})$ (respectively, $\text{Adv}_{\Pi}^{\text{int-ctxt}}(\mathcal{A})$) is a negligible function in the security parameter $\lambda$.

In terms of the resources consumed by the adversary, this means the negligible bound holds uniformly over all adversaries whose:
- Running time $t$ is polynomial in $\lambda$,
- Number of encryption queries $q_e$ is polynomial in $\lambda$,
- Total length of all encryption queries $\sigma$ (in bits) is polynomial in $\lambda$.

Thus, an AE scheme is secure if no efficient adversary (bounded in time, query count, and data volume) can distinguish encrypted messages with non-negligible advantage, or forge a valid new ciphertext with non-negligible probability.
```

Wait, should I mention that AE security is the *combination* of both? The prompt says "Security for AE schemes is defined in terms of the combination of two security notions... Give definitions of these two security notions... In each case, define the adversary’s advantage, and state what it means for an AE scheme to be secure in terms of the resources consumed by the adversary."
So I've covered it.

One minor point: sometimes INT-CTXT is defined with a decryption oracle allowed before and after the challenge, but that's usually INT-PXT or a stronger notion. The standard INT-CTXT (Bellare-Rogaway 1996) only has encryption oracle. I'll stick to encryption oracle only, as it's the standard baseline. I will explicitly state that the adversary only has access to the encryption oracle to be safe.

Let's review the prompt: "state what it means for an AE scheme to be secure in terms of the resources consumed by the adversary."
I've stated: running time, number of queries, total query length are polynomial, and advantages are negligible.

Is there anything else? "using diagrams to illustrate your answer if you wish." I'll skip diagrams as formal definitions are clearer and diagrams are optional. I could add a small ASCII diagram if I want, but it's not necessary. I'll stick to the text.

One detail: IND-CPA advantage definition. Sometimes it's defined as $| \Pr[\text{Exp}_1=1] - \Pr[\text{Exp}_0=1] |$. My definition matches this.
Another detail: INT-CTXT advantage. Sometimes it's defined as just the probability of winning. I'll use that.

I will formulate the final answer carefully.
I should make sure the markdown is clean.
I'll output exactly what's needed.
No extra fluff.
Ready.
