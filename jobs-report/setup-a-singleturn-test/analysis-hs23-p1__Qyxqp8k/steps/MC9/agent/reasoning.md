The user wants me to solve MC9 from an exam.

**Question MC9:**
If $f: \mathbb{R}^2 \to \mathbb{R}$ is continuous and positive, and the limit
$$\lim_{R \to \infty} \int_{[-R, R]^2} f(x, y) \, dx \, dy$$
exists, then the limit
$$\lim_{R \to \infty} \int_{B_R(0)} f(x, y) \, dx \, dy$$
also exists, and the two limits are equal.

Let $I_1 = \lim_{R \to \infty} \int_{[-R, R]^2} f(x, y) \, dx \, dy$ and $I_2 = \lim_{R \to \infty} \int_{B_R(0)} f(x, y) \, dx \, dy$.
The integral of a positive continuous function over $\mathbb{R}^2$ is well-defined (as an improper Riemann integral or Lebesgue integral) and is independent of the exhaustion by compact sets, provided the limit exists for one reasonable exhaustion? Wait.
Actually, for non-negative functions, the integral over $\mathbb{R}^2$ is defined as the supremum of integrals over compact sets, or the limit over any increasing sequence of compact sets that exhausts $\mathbb{R}^2$.
Specifically, let $A_R = [-R, R]^2$ and $B_R = B_R(0)$.
We know that $B_R(0) \subset A_{R\sqrt{2}}$ and $A_R \subset B_{R\sqrt{2}}$.
Since $f \ge 0$, the integrals are monotonically increasing with respect to set inclusion.
Let $I(R) = \int_{[-R,R]^2} f$. The limit $L_1 = \lim_{R\to\infty} I(R)$ exists (given).
Let $J(R) = \int_{B_R(0)} f$. We want to show $\lim_{R\to\infty} J(R)$ exists and equals $L_1$.
For any $R > 0$, $B_R \subset A_{R\sqrt{2}}$, so $J(R) \le I(R\sqrt{2})$.
Also $A_R \subset B_{R\sqrt{2}}$, so $I(R) \le J(R\sqrt{2})$.
Taking limits as $R \to \infty$:
$\limsup J(R) \le \lim I(R\sqrt{2}) = L_1$.
$\liminf J(R) \ge \lim I(R) = L_1$.
Thus $\lim J(R) = L_1$.
So the statement is True.

Wait, is there any catch? "stetig und positiv" (continuous and positive).
Yes, for non-negative functions, the improper integral is independent of the exhausting family of compact sets, as long as the sets eventually contain any compact set.
The statement says "Wenn ... dann existiert auch ... und die beiden Grenzwerte sind gleich." This is a standard theorem in analysis (uniqueness of improper integrals for positive functions, or monotone convergence theorem for Riemann integrals on increasing domains).
So the answer should be A) Wahr.

Let me double check.
Is it possible that the limit over squares exists but over disks does not?
No, because of the inclusion $B_R \subset A_{R\sqrt{2}} \subset B_{2R}$.
Since $f \ge 0$, $F_{disk}(R)$ and $F_{square}(R)$ are both monotonically increasing.
If $\lim_{R\to\infty} F_{square}(R) = L$, then for any $\epsilon > 0$, there is $R_0$ such that for $R > R_0$, $L - \epsilon < F_{square}(R) < L$.
For large $R$, $A_{R/\sqrt{2}} \subset B_R \subset A_R$.
So $F_{square}(R/\sqrt{2}) \le F_{disk}(R) \le F_{square}(R)$.
Taking limits, $L \le \lim F_{disk}(R) \le L$.
So the limit exists and equals $L$.
Therefore, the statement is true.

Let's quickly review the options.
A) Wahr.
B) Falsch.

The correct choice is A.

Format:
```json
{"selected": "A"}
```

Wait, let's consider if "positiv" means $>0$ or $\ge 0$. It doesn't matter for this monotonicity argument.
Is there any subtlety about improper Riemann integrals vs Lebesgue? The problem states "stetig und positiv", so Riemann integrals over bounded domains are fine. The limit is the standard definition of the improper integral over $\mathbb{R}^2$. It is a known fact that for positive functions, the improper integral is independent of the exhausting compact sets.

Therefore, A is correct.
I will output the JSON.
Check one more time:
Question: "Wenn $f: \mathbb{R}^2 \to \mathbb{R}$ stetig und positiv ist, und der Grenzwert $\lim_{R \to \infty} \int_{[-R, R]^2} f(x, y) \, dx \, dy$ existiert, dann existiert auch der Grenzwert $\lim_{R \to \infty} \int_{B_R(0)} f(x, y) \, dx \, dy$, und die beiden Grenzwerte sind gleich."
Answer: A) Wahr.
Everything aligns.
Done. 
I'll produce exactly the requested JSON.
{"selected": "A"}
No extra text.
One minor point: Sometimes "positiv" in German means $\ge 0$, but even if $>0$, it's the same.
The logic holds.
Final answer: A.
Proceeding. 
Output matches request.
```json
{"selected": "A"}
```
Done. 
Self-Correction/Verification during thought:
Could there be a case where the square limit exists but the disk limit doesn't? No, because of the sandwich theorem with the scaling factors.
$B_R \subset [-R, R]^2 \subset B_{R\sqrt{2}}$.
So $\int_{B_R} f \le \int_{[-R,R]^2} f \le \int_{B_{R\sqrt{2}}} f$.
If $\lim_{R\to\infty} \int_{[-R,R]^2} f = L$, then by squeeze theorem, $\lim_{R\to\infty} \int_{B_R} f = L$.
Since $f \ge 0$, the integrals are finite and monotonic, so limits exist.
Statement is definitely True.
Answer is A.
Ready. 
Output matches exactly. 
Proceeds. 
[End of reasoning]
