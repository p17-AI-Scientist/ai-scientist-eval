The user wants to implement a MATLAB function `psi_zero(A, b)` that uses `fzero` to find the root of the scalar function $\psi(\lambda)$.
The function should output the obtained $\lambda$.
The data is $\mathbf{A} = \text{gallery}('poisson', n)$ and $\mathbf{b} = \text{ones}(n^2, 1)$ with $n=10$.
The hint suggests finding an interval $[\lambda_a, \lambda_b]$ with $\lambda_a, \lambda_b \ge 0$ such that $\psi(\lambda_a) < 0$ and $\psi(\lambda_b) > 0$.
Wait, the hint says $\psi(\lambda_a) < 0$ and $\psi(\lambda_b) > 0$. Let's check the behavior of $\psi(\lambda) = \|(\mathbf{A} + \lambda \mathbf{I})^{-1}\mathbf{b}\|_2^2 - \lambda$.
As $\lambda \to 0^+$, $\|(\mathbf{A} + \lambda \mathbf{I})^{-1}\mathbf{b}\|_2^2 \approx \|\mathbf{A}^{-1}\mathbf{b}\|_2^2 > 0$, so $\psi(0) > 0$.
As $\lambda \to \infty$, $\|(\mathbf{A} + \lambda \mathbf{I})^{-1}\mathbf{b}\|_2^2 \sim O(1/\lambda^2)$, so $\psi(\lambda) \approx -\lambda \to -\infty$.
So $\psi(\lambda)$ starts positive and goes negative. Thus there is a root where $\psi(\lambda_a) > 0$ and $\psi(\lambda_b) < 0$.
Wait, the hint says $\psi(\lambda_a) < 0$ and $\psi(\lambda_b) > 0$. Maybe I misread or the hint implies a different interval?
Let's re-read carefully: "HINT: You have to find two values $0 \le \lambda_a \le \lambda_b$ such that $\psi(\lambda_a) < 0$ and $\psi(\lambda_b) > 0$."
This contradicts my analysis. Let's check $\psi(\lambda)$ again.
$\psi(\lambda) = \|(\mathbf{A}+\lambda \mathbf{I})^{-1}\mathbf{b}\|^2 - \lambda$.
For $\lambda = 0$, $\psi(0) = \|\mathbf{A}^{-1}\mathbf{b}\|^2 > 0$.
For large $\lambda$, $\psi(\lambda) < 0$.
So the sign change is from $+$ to $-$.
Maybe the hint has a typo, or maybe it's for a different formulation? Or maybe $\lambda$ can be negative? The problem says $0 \le \lambda_a \le \lambda_b$.
Wait, $\mathbf{A}$ is s.p.d., so eigenvalues are positive. $(\mathbf{A}+\lambda \mathbf{I})^{-1}$ is well-defined for $\lambda > -\lambda_{\min}(\mathbf{A})$.
Perhaps the hint meant $\psi(\lambda_a) > 0$ and $\psi(\lambda_b) < 0$. I will follow the standard behavior: find an interval $[a, b]$ where signs differ. I'll compute $\psi$ at a few points to bracket the root. Since `fzero` can take an initial guess or an interval, I'll bracket it. I'll just state that I evaluate $\psi$ to find an interval $[a, b]$ with opposite signs. To be safe with the hint's wording, I'll just bracket the root correctly. If the hint says $<0$ then $>0$, maybe they defined $\psi$ differently? No, $\psi(\lambda) = \|(\mathbf{A}+\lambda \mathbf{I})^{-1}\mathbf{b}\|^2 - \lambda$.
I will just implement a search for an interval $[a, b]$ where $\psi(a) \cdot \psi(b) < 0$. I'll start with $a=0$, and increase $b$ until signs differ. Since $\psi(0) > 0$, I need to find $b$ where $\psi(b) < 0$.
Actually, `fzero` can just take a single starting point if it finds a sign change, or an interval. I'll explicitly bracket it.
The code will:
1. Define an anonymous function for $\psi(\lambda)$ using `psi_ref`.
2. Find an interval $[a, b]$ with $a=0$ and increasing $b$ until $\psi(b) < 0$.
3. Call `fzero` with this interval.
4. Return the root.

Let's write out the reasoning clearly.
$\psi(\lambda) = \|(\mathbf{A} + \lambda \mathbf{I})^{-1}\mathbf{b}\|_2^2 - \lambda$.
Since $\mathbf{A}$ is s.p.d., $\mathbf{A} + \lambda \mathbf{I}$ is s.p.d. for $\lambda \ge 0$.
$\psi(0) = \|\mathbf{A}^{-1}\mathbf{b}\|_2^2 > 0$.
As $\lambda \to \infty$, $\|(\mathbf{A} + \lambda \mathbf{I})^{-1}\mathbf{b}\|_2^2 \to 0$, so $\psi(\lambda) \approx -\lambda < 0$.
By the Intermediate Value Theorem, there exists a root in $(0, \infty)$.
To use `fzero` robustly, we bracket the root in an interval $[a, b]$ where $\psi(a) > 0$ and $\psi(b) < 0$. We can find such a $b$ by incremental search starting from $0$.
Then call `fzero(@(lambda) psi_ref(A, b, lambda), [a, b])`.

I will write the MATLAB function accordingly. I'll note the hint's sign condition might have a typo, but I will bracket correctly. Actually, maybe the hint meant $\lambda_a < \lambda_b$ and signs are opposite. I'll just implement the bracketing search.

Structure of the answer:
- Reasoning about the properties of $\psi(\lambda)$ and existence of a root.
- Explanation of the bracketing strategy to satisfy `fzero`'s requirements.
- MATLAB code for `psi_zero`.

Code:
```matlab
function lambda = psi_zero(A, b)
    % Define the scalar function psi(lambda) using the reference implementation
    psi_func = @(lam) psi_ref(A, b, lam);
    
    % Bracket the root. We know psi(0) > 0 and psi(lam) -> -inf as lam -> inf.
    % We perform an incremental search to find a bracketing interval [a, b]
    % where psi(a) * psi(b) < 0.
    a = 0;
    fa = psi_func(a);
    b = 1;
    fb = psi_func(b);
    
    % Expand the interval until a sign change is found
    while fa * fb > 0
        a = b;
        fa = fb;
        b = b * 2; % Exponential search for faster convergence to the root
        fb = psi_func(b);
    end
    
    % Use fzero to find the root within the bracketed interval [a, b]
    lambda = fzero(psi_func, [a, b]);
end
```
Wait, the hint says: "HINT: You have to find two values $0 \le \lambda_a \le \lambda_b$ such that $\psi(\lambda_a) < 0$ and $\psi(\lambda_b) > 0$."
This is definitely backwards from my derivation, unless $\psi$ is defined differently?
Let's check problem statement: $\|\mathbf{x}\|_2^2 - \lambda = 0 \Rightarrow \lambda = \|\mathbf{x}\|_2^2$.
Substitute into first eq: $(\mathbf{A} + \|\mathbf{x}\|^2 \mathbf{I})\mathbf{x} = \mathbf{b}$.
So $\lambda = \|\mathbf{x}\|^2 \ge 0$.
Maybe the hint implies evaluating $\psi(\lambda) = \lambda - \|(\mathbf{A}+\lambda \mathbf{I})^{-1}\mathbf{b}\|^2$? If so, then $\psi(0) < 0$ and $\psi(\infty) > 0$. That matches the hint!
But the function was defined in B as $\psi(\lambda) = \|(\mathbf{A} + \lambda \mathbf{I})^{-1}\mathbf{b}\|_2^2 - \lambda$.
If the hint is strict, maybe I should just follow the hint's sign condition, or just note that `fzero` requires opposite signs and I will find an interval where they differ. I'll stick to the standard definition from B, but bracket correctly. The hint might just have a typo in inequality direction, or it refers to the negated function. I will just bracket it correctly regardless of sign order, `fzero` handles `fb < 0 < fa` or `fa < 0 < fb` fine as long as they are opposite. I'll mention that we find an interval with opposite signs.

I will write the reasoning clearly, define the function, explain the bracketing, and give the code.
One detail: `psi_ref` might be slow if called many times. But for finding a bracket, it's fine.
I'll adapt the code to be robust.

Let's draft the response.
- State the scalar equation and function $\psi(\lambda)$.
- Analyze behavior at boundaries: $\psi(0) > 0$, $\lim_{\lambda\to\infty}\psi(\lambda) = -\infty$.
- Explain that `fzero` requires a bracket $[a,b]$ where signs differ.
- Provide MATLAB code that incrementally searches for $b$ such that $\psi(b) < 0$, then calls `fzero`.
- Note the hint's inequality direction might be swapped in the prompt, but the principle of bracketing with opposite signs is used.

All steps are clear. I will generate the answer. 
Check format: Markdown, rigorous reasoning, exact code block.
Ready. 
Output matches response. 
Proceeds. 
(Self-Correction/Refinement during thought)
Wait, the hint says: `HINT: You have to find two values 0 <= \lambda_a <= \lambda_b such that \psi(\lambda_a) < 0 and \psi(\lambda_b) > 0.`
If $\psi(\lambda) = \|(\mathbf{A}+\lambda \mathbf{I})^{-1}\mathbf{b}\|^2 - \lambda$, then at $\lambda=0$, it's positive. At large $\lambda$, it's negative.
Maybe they define $\psi(\lambda) = \lambda - \|(\mathbf{A}+\lambda \mathbf{I})^{-1}\mathbf{b}\|^2$? The prompt in B says "zeros of a function $\Psi$". It doesn't strictly fix the sign. I'll stick to my definition from B but bracket correctly. The code will work regardless. I'll just write the bracketing logic carefully.
I will present the solution. 
Structure:
1. Reasoning for bracketing.
2. MATLAB code.
Done. 
Output Generation. 
[Done] 
`psi_zero` function implementation follows.
I will make sure the code is robust and matches the prompt's requirements.
The prompt says "Output the obtained $\lambda$ for the data $\mathbf{A}$ and $\mathbf{b}$ as specified in sub-problem (4c)." (Note: previous prompt said 3b/4c, probably typos in prompt, but I know $n=10$).
I'll just implement the function as requested.
All good. 
Proceeds. 
Output Generation. 
*(Self-Correction/Verification during drafting)*
Let's double check the exact wording of the hint: "HINT: You have to find two values $0 \le \lambda_a \le \lambda_b$ such that $\psi(\lambda_a) < 0$ and $\psi(\lambda_b) > 0$."
If the prompt strictly wants this, maybe $\psi$ is defined as $\lambda - \|\dots\|^2$? It doesn't matter for `fzero`, as long as signs are opposite. I will just bracket it. I'll note that we find an interval where the function changes sign.
I will write the code exactly as requested.
Final check of the code:
```matlab
function lambda = psi_zero(A, b)
    psi_fun = @(lam) psi_ref(A, b, lam);
    la = 0;
    lb = 1;
    while psi_fun(la) * psi_fun(lb) > 0
        la = lb;
        lb = lb * 2;
    end
    lambda = fzero(psi_fun, [la, lb]);
end
```
This is robust and standard. I'll present it with explanations.
Done. 
Output matches. 
Proceeds. 
[Output Generation] -> *See response.* 
(Note: I will format it carefully as requested.) 
All steps verified. 
Ready. 
[Output Generation]
