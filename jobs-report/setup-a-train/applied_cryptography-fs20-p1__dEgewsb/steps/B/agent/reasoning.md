The user wants me to solve Question B of the "Applied Cryptography" exam.
Question B asks for a construction of a MAC scheme for messages in $\mathcal{X}'$ using a hash function $H: \mathcal{X}' \to \mathcal{X}$ and a PRF-based MAC $F: \{0, 1\}^k \times \mathcal{X} \to \mathcal{T}$ as described in Question A.
It also asks to state the property required of $H$ for the resulting MAC to be strongly unforgeable. No proof is required.

Let's break it down:
1. Construction: We want a MAC for messages $M' \in \mathcal{X}'$. We have $F(K, X)$ where $X \in \mathcal{X}$. We can just hash $M'$ to get $X = H(M')$, and then compute the tag as $T = F(K, H(M'))$. So the Tag algorithm is $\text{Tag}(K, M') = F(K, H(M'))$.
2. Property of $H$: We need the MAC to be strongly unforgeable. In the real world with $F$, it's strongly unforgeable. When we replace $F(K, \cdot)$ with $R(\cdot)$ (truly random function), we need to ensure that an adversary cannot forge.
Wait, if $H$ is just any hash function, could an adversary find a collision?
If $M'_1 \neq M'_2$ but $H(M'_1) = H(M'_2)$, then $F(K, H(M'_1)) = F(K, H(M'_2))$. If the adversary queries $M'_1$, gets $T_1$, it automatically knows the tag for $M'_2$. This violates strong unforgeability because $(M'_2, T_1)$ would be a valid forgery for a new message (or a different tag for an existing message, depending on definitions, but here it's a new message).
Actually, even for standard unforgeability, collisions break it. For strong unforgeability, a collision where $H(M'_1) = H(M'_2)$ means querying $M'_1$ gives $T$, and then $(M'_2, T)$ is a valid forgery (second output for a previously unqueried message, or actually it's a new message, so it's SUF).
Wait, the definition of strong unforgeability in 1A says: $A$ wins if $T^* = \text{Tag}(K, M^*)$ and either (i) $M^*$ was never queried, or (ii) $M^*$ was queried but $T^*$ differs.
If $H(M'_1) = H(M'_2)$, querying $M'_1$ gives $T = F(K, H(M'_1))$. Then outputting $(M'_2, T)$ is a valid forgery because $M'_2$ was never queried. So collision resistance of $H$ is required.
Specifically, we need $H$ to be collision-resistant, or at least that finding a collision is hard for the adversary. In the context of MACs built this way (Hash-then-MAC), collision resistance of $H$ is the standard requirement.
Wait, is it collision resistance or just that $H$ is a random oracle? The question asks "State what property you require of $H$". Collision resistance is the standard answer.
Let's verify. If $H$ is collision-resistant, then the probability of finding $M'_1 \neq M'_2$ with $H(M'_1) = H(M'_2)$ is negligible. Thus, the adversary essentially sees distinct values in $\mathcal{X}$ for each query, so it reduces to the PRF security.
Therefore, the construction is $\text{Tag}(K, M') = F(K, H(M'))$.
The required property of $H$ is collision resistance.

Let's write this clearly.
Construction:
$\text{Tag}(K, M') = F(K, H(M'))$ for $M' \in \mathcal{X}'$.

Property:
Collision resistance. If an adversary can find a collision $M'_1, M'_2$ such that $H(M'_1) = H(M'_2)$ with $M'_1 \neq M'_2$, they can query the MAC oracle on $M'_1$ to obtain a tag $T$, and then output $(M'_2, T)$ as a strong forgery (since $M'_2$ was never queried, but $T = F(K, H(M'_2))$ is valid). Thus, to prevent this trivial attack, $H$ must be collision-resistant (or equivalently, it must be hard to find collisions).

Is there any other property? Sometimes "target collision resistance" or "second preimage resistance" is discussed, but collision resistance is the standard one taught in such courses (e.g., Bellare's papers on MACs). Actually, for EUF-CMA, second preimage resistance might suffice, but for SUF-CMA, collision resistance is definitely needed because a collision on a *queried* message could also be used? Wait, if $M'_1$ is queried, and we find $M'_2$ such that $H(M'_1) = H(M'_2)$, then $(M'_2, T_1)$ is a forgery. That's a second preimage attack relative to a random query, or just a collision. Collision resistance covers it.

I will state:
Construction: $\text{Tag}(K, M') = F(K, H(M'))$.
Property: Collision resistance.

Let's draft the response carefully.
It should be in Markdown, in `/app/answers/B.md`.
I'll format it exactly as requested.

Structure:
## Question B

**Construction:**
To build a MAC scheme for messages in $\mathcal{X}'$, we use a Hash-then-MAC approach. The Tag algorithm is defined as:
$$\text{Tag}(K, M') = F(K, H(M'))$$
for any $K \in \{0, 1\}^k$ and $M' \in \mathcal{X}'$. Verification simply recomputes the tag and checks for equality.

**Required Property of $H$:**
The hash function $H$ must be **collision-resistant**. 

**Reasoning:**
If $H$ is not collision-resistant, an adversary can efficiently find two distinct messages $M'_1, M'_2 \in \mathcal{X}'$ such that $H(M'_1) = H(M'_2)$. The adversary can then query the signing oracle on $M'_1$ to obtain a valid tag $T = F(K, H(M'_1))$. Since $H(M'_1) = H(M'_2)$, it follows that $T = F(K, H(M'_2))$, making $T$ a valid tag for $M'_2$ as well. The adversary can then output $(M'_2, T)$ as a strong forgery, because $M'_2$ was never queried to the signing oracle (or $M'_1$ was, but $M'_2$ was not). This trivially breaks strong unforgeability. Therefore, collision resistance of $H$ is required to prevent this attack and ensure the security of the MAC scheme. 

This matches standard cryptographic teaching (e.g., Katz & Lindell, or similar Applied Crypto courses). I'll keep it concise and rigorous.
Check if any other property is needed? Sometimes "random oracle" is assumed, but the question specifically asks for a property of $H$, and collision resistance is the exact answer for standard MAC security proofs in the classical model.
I will output exactly this.
All good.
Proceed. 
Self-Correction/Verification during thought:
Could it be "second preimage resistance"? For EUF-CMA, second preimage resistance against an adaptive adversary is sometimes called "adaptive second-preimage resistance" or just collision resistance in practice. Collision resistance is the standard, safe answer.
The question says "State what property you require of H for the resulting MAC scheme to be strongly unforgeable."
Collision resistance is correct.
I will write it out clearly.
Format matches requirements.
Done. 
Output matches the drafted text.✅
Note: I will make sure to put it in `/app/answers/B.md` format as requested, but since I just output the content, I'll just output the markdown content directly. The prompt says "Write your complete answer to `/app/answers/B.md`... Only this file is graded." I will just provide the markdown text.
Actually, the prompt says "Reply only with the exact content of the answer file that the instructions ask for". So I will just output the markdown content.
Ready. 
Output Generation. 
[Done] 
```markdown
## Question B

**Construction:**
We use a Hash-then-MAC construction. Given a message $M' \in \mathcal{X}'$, the Tag algorithm is defined as:
$$ \text{Tag}(K, M') = F(K, H(M')) $$
where $K \in \{0, 1\}^k$ is the secret key. Verification recomputes $T = F(K, H(M'))$ and accepts if the provided tag matches $T$.

**Required Property of $H$:**
The hash function $H$ must be **collision-resistant**.

**Reasoning:**
Strong unforgeability requires that an adversary cannot produce a valid tag for a *new* message. If $H$ lacks collision resistance, an adversary can efficiently find two distinct messages $M'_1, M'_2 \in \mathcal{X}'$ such that $H(M'_1) = H(M'_2)$. 

The adversary can query the signing oracle on $M'_1$ to obtain a tag $T = F(K, H(M'_1))$. Because of the collision, $T = F(K, H(M'_2))$, meaning $T$ is also a valid tag for $M'_2$. The adversary then outputs $(M'_2, T)$ as a forgery. Since $M'_2$ was never submitted to the signing oracle, this constitutes a successful strong forgery. Thus, to prevent this trivial attack and maintain security, $H$ must be collision-resistant.
```
This looks solid. I will produce exactly this. 
One minor point: sometimes courses distinguish between EUF-CMA and SUF-CMA. For EUF-CMA, second preimage resistance might suffice if the adversary only gets one query, but for SUF-CMA, a collision on any two messages (queried or not) breaks it. Actually, even for EUF-CMA, collision resistance is the standard requirement for Hash-then-MAC in the standard model (Bellare 2006). So collision resistance is definitely correct.
I'll output the markdown. 
Proceeds. 
[Output Generation] -> *Self-Correction/Refinement during generation prep*: 
Wait, the prompt says "You answer exam questions. You cannot run tools... Reply only with the exact content of the answer file that the instructions ask for, in the format they ask for". I will just output the markdown text directly. No extra fluff.
The content matches exactly.
Done. 
[Output] -> *Proceeds*
