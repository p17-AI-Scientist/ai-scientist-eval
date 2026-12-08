The question asks for a high-level explanation of why the Carter-Wegman MAC scheme is secure.
The scheme is defined as $\text{Tag}(K_1, K_2, N, M) = F(K_1, N) + H(K_2, M)$, where $F$ is a PRF and $H$ is an $\epsilon$-DUHF.
The security needs to be explained by considering two cases:
i) The adversary outputs a forgery for a nonce $N^*$ not used in any query.
ii) The adversary outputs a forgery for a nonce $N^*$ that was previously used.

Let's break down the explanation.

Case i: New nonce $N^*$
If the adversary queries a new nonce $N^*$, the value $F(K_1, N^*)$ is a pseudorandom value in $\mathcal{T}$.
From the adversary's perspective, $F(K_1, N^*)$ is uniformly distributed and independent of any other values seen, because $F$ is a PRF (or even if it's a truly random function, it's uniform and independent).
The actual tag for $(N^*, M^*)$ is $F(K_1, N^*) + H(K_2, M^*)$.
Since $F(K_1, N^*)$ is uniformly random in $\mathcal{T}$, the sum $F(K_1, N^*) + H(K_2, M^*)$ is also uniformly random in $\mathcal{T}$, independent of the adversary's view (which only contains tags for other nonces and messages).
Therefore, the probability that the adversary guesses the correct tag $T^*$ for $(N^*, M^*)$ is exactly $1/|\mathcal{T}|$, which is negligible.

Case ii: Previously used nonce $N^*$
If the adversary queries a nonce $N^*$ that was previously used (say, in a query $(N^*, M)$), the adversary knows the tag $T = F(K_1, N^*) + H(K_2, M)$.
The adversary wants to forge a tag $T^*$ for a different message $M^*$ (otherwise it's trivial or trivially invalid if we require distinct message-tag pairs, but SUF allows the same message if the tag is different).
So we need $T^* = F(K_1, N^*) + H(K_2, M^*)$.
We can rearrange this: $F(K_1, N^*) = T^* - H(K_2, M^*)$.
We also know from the previous tag: $F(K_1, N^*) = T - H(K_2, M)$.
Equating the two gives: $T^* - H(K_2, M^*) = T - H(K_2, M)$, which implies $H(K_2, M) - H(K_2, M^*) = T - T^*$.
Let $\delta = T - T^*$. The adversary wants to find $M^*$ such that $H(K_2, M) - H(K_2, M^*) = \delta$.
This is exactly the definition of a difference collision for the DUHF $H$.
Since $H$ is an $\epsilon$-DUHF, the probability that $H(K_2, M) - H(K_2, M^*) = \delta$ for any fixed $\delta \neq 0$ (which it is, since $T \neq T^*$ for a valid forgery) is at most $\epsilon$.
Thus, the adversary's success probability in this case is bounded by $\epsilon$.

Putting it together, the total advantage is roughly $1/|\mathcal{T}| + \epsilon$, which is negligible if $H$ is a good DUHF and $|\mathcal{T}|$ is large.

Let's structure the answer clearly as requested.
- Define the scheme briefly: $T = F(K_1, N) + H(K_2, M)$.
- Explain Case (i): New nonce. The term $F(K_1, N^*)$ acts as a one-time pad over the group $\mathcal{T}$. It masks $H(K_2, M^*)$ perfectly. Since $F(K_1, N^*)$ is uniformly random (from PRF property), the sum is uniformly random. Guessing probability is $1/|\mathcal{T}|$.
- Explain Case (ii): Reused nonce. The adversary knows $T = F(K_1, N^*) + H(K_2, M)$. To forge $T^* = F(K_1, N^*) + H(K_2, M^*)$ for $M^* \neq M$, they must satisfy $H(K_2, M) - H(K_2, M^*) = T - T^* = \delta$. This requires a difference collision in $H$. By the $\epsilon$-DUHF property, the probability of this happening is at most $\epsilon$.
- Conclude that the scheme is secure because the adversary's success probability is bounded by the negligible probability of guessing the PRF output ($1/|\mathcal{T}|$) plus the small DUHF collision probability $\epsilon$.

Check for rigor and completeness.
The prompt asks to "Explain at a high-level why this MAC is secure, by considering the two cases...".
I will write out the explanation clearly.

Structure:
- Introduction: Carter-Wegman construction $T = F(K_1, N) + H(K_2, M)$.
- Case 1: New Nonce ($N^*$ not queried).
  - $F(K_1, N^*)$ is pseudorandom/uniform.
  - Acts as a one-time pad for $H(K_2, M^*)$.
  - Adversary sees $T^*$ as uniformly random in $\mathcal{T}$.
  - Probability of guessing correctly is $1/|\mathcal{T}|$.
- Case 2: Reused Nonce ($N^*$ was queried with $M$).
  - Adversary knows $T = F(K_1, N^*) + H(K_2, M)$.
  - Wishes to forge $T^* = F(K_1, N^*) + H(K_2, M^*)$ for $M^* \neq M$.
  - Subtracting the equations yields $H(K_2, M) - H(K_2, M^*) = T - T^* = \delta$.
  - This requires finding a message $M^*$ such that the difference hash equals a specific $\delta$.
  - By the $\epsilon$-DUHF property, $\Pr[H(K_2, M) - H(K_2, M^*) = \delta] \le \epsilon$.
  - Thus, the forgery probability is bounded by $\epsilon$.
- Conclusion: The overall security relies on $1/|\mathcal{T}|$ for new nonces and $\epsilon$ for reused nonces, both negligible for well-chosen parameters.

This covers all points requested. I will draft it carefully.
One minor point: The prompt says "where N is the nonce, M is the message and K1, K2 are keys." I'll stick to that notation.
I'll format it nicely in Markdown.
Ready. 
Let's generate the response. 
Self-Correction/Refinement during thought: 
Should I mention that the group operation must be a group? The prompt says "inverse of some group operation "+"". So yes, it's a group.
Should I mention that $F$ is a PRF? The prompt says "combining a PRF F". So yes.
The explanation is solid.
I will produce the exact answer now. 
Output matches the requested format.
All good. 
Proceeding. 
[Output Generation] -> *Proceeds*
