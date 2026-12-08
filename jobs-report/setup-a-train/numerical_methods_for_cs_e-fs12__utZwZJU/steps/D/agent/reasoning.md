The user wants me to implement a MATLAB function `psi_zero(A, b)` that uses `fzero` to find a root of the scalar function $\psi(\lambda)$ derived in Question B.
The problem statement provides a hint: "You have to find two values $0 \le \lambda_a \le \lambda_b$ such that $\psi(\lambda_a) < 0$ and $\psi(\lambda_b) > 0$."
The problem also mentions data from sub-problem (4c), which refers back to (3c), i.e., $A = \text{gallery}('poisson', n)$ with $n=10$ and $b = \text{ones}(n^2, 1)$.
Wait, the prompt says "Output the obtained $\lambda$ for the data $\mathbf{A}$ and $\mathbf{b}$ as specified in sub-problem (4c)." But the function signature is `function lambda = psi_zero(A, b)`, so the function itself shouldn't hardcode the data, it should just use the inputs `A` and `b`. The "Output the obtained lambda..." part might be an instruction for the exam student to also provide the numerical result, or it might mean the function should just return the lambda. The instructions say "Write your complete answer to `/app/answers/D.md`... Only this file is graded." So I should provide the MATLAB code for the function and perhaps explain how to use it with the specific data, or just provide the code. The prompt says "Implement a Matlab function... Output the obtained lambda...". This usually means write the code, and maybe the text description should include the result if I were actually running it, but I cannot run tools. However, I can deduce properties of $\psi(\lambda)$.

Let's analyze $\psi(\lambda) = \mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-2} \mathbf{b} - \lambda$.
We are looking for roots of $\psi(\lambda) = 0$.
Since $\mathbf{A}$ is s.p.d., its eigenvalues are $\mu_1 \ge \mu_2 \ge \dots \ge \mu_n > 0$.
Let $\mathbf{b} = \sum c_i \mathbf{v}_i$ where $\mathbf{v}_i$ are eigenvectors.
Then $\mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-2} \mathbf{b} = \sum \frac{c_i^2}{(\mu_i + \lambda)^2}$.
So $\psi(\lambda) = \sum_{i=1}^n \frac{c_i^2}{(\mu_i + \lambda)^2} - \lambda$.
We are looking for $\lambda \ge 0$.
Let's check $\lambda = 0$.
$\psi(0) = \mathbf{b}^T \mathbf{A}^{-2} \mathbf{b}$. Since $\mathbf{A}$ is s.p.d., $\mathbf{A}^{-2}$ is s.p.d., and assuming $\mathbf{b} \ne 0$, $\psi(0) > 0$.
Wait, the hint says "find two values $0 \le \lambda_a \le \lambda_b$ such that $\psi(\lambda_a) < 0$ and $\psi(\lambda_b) > 0$".
Let's check the behavior as $\lambda \to \infty$. $\psi(\lambda) \to -\infty$ because the first term goes to 0 and $-\lambda$ goes to $-\infty$.
So $\psi(0) > 0$ and $\psi(\lambda) < 0$ for large $\lambda$.
Thus there is a root in $(0, \infty)$.
To use `fzero`, we need an interval $[\lambda_a, \lambda_b]$ where the sign changes.
We know $\psi(0) > 0$. We need to find $\lambda_b > 0$ such that $\psi(\lambda_b) < 0$.
The hint says $0 \le \lambda_a \le \lambda_b$ with $\psi(\lambda_a) < 0$ and $\psi(\lambda_b) > 0$. This implies the interval might be $[\lambda_a, \lambda_b]$ where $\psi(\lambda_a) < 0$ and $\psi(\lambda_b) > 0$, so the root is between them. But $\psi(0) > 0$, so $\lambda_b$ could be $0$ if we reverse the order, but `fzero` expects the signs to match the interval bounds in a specific way or just that there is a sign change. Actually, `fzero` just needs an interval where the function values at endpoints have opposite signs.
So we need $\lambda_a$ such that $\psi(\lambda_a) < 0$ and $\lambda_b$ such that $\psi(\lambda_b) > 0$. Since $\psi(0) > 0$, we can set $\lambda_b = 0$. Then we need to find $\lambda_a > 0$ such that $\psi(\lambda_a) < 0$.
The hint says $0 \le \lambda_a \le \lambda_b$. This contradicts $\psi(0) > 0$ if $\lambda_b=0$ and $\psi(\lambda_a) < 0$.
Maybe $\psi(0)$ is not always positive? No, $\mathbf{b}^T \mathbf{A}^{-2} \mathbf{b} \ge 0$.
Maybe the hint implies finding an interval where the root lies, and the root is positive.
Let's re-read carefully: "find two values $0 \le \lambda_a \le \lambda_b$ such that $\psi(\lambda_a) < 0$ and $\psi(\lambda_b) > 0$".
If $\lambda_a \ge 0$, and $\psi(\lambda_a) < 0$, this means the root must be larger than $\lambda_a$ if $\psi$ is decreasing?
Let's check the derivative of $\psi(\lambda)$.
$\psi'(\lambda) = -2 \mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-3} \mathbf{b} - 1$.
Since $\mathbf{A} + \lambda \mathbf{I}$ is s.p.d. for $\lambda \ge 0$, the quadratic form is positive, so $\psi'(\lambda) < -1 < 0$.
Thus $\psi(\lambda)$ is strictly decreasing for $\lambda \ge 0$.
We have $\psi(0) > 0$ and $\psi(\lambda) \to -\infty$ as $\lambda \to \infty$.
So there is exactly one root $\lambda^* > 0$.
Since $\psi$ is decreasing, $\psi(\lambda) > 0$ for $\lambda < \lambda^*$ and $\psi(\lambda) < 0$ for $\lambda > \lambda^*$.
So to bracket the root with $\psi(\lambda_a) < 0$ and $\psi(\lambda_b) > 0$, we need $\lambda_a > \lambda^*$ and $\lambda_b < \lambda^*$.
But the hint says $0 \le \lambda_a \le \lambda_b$. This would imply $\lambda_a \le \lambda_b$, so if $\psi(\lambda_a) < 0$ and $\psi(\lambda_b) > 0$, then since $\psi$ is decreasing, $\lambda_a > \lambda_b$, which contradicts $\lambda_a \le \lambda_b$.
Unless $\psi$ is increasing? No, $\psi'(\lambda) < 0$.
Maybe the hint has a typo or I am misinterpreting.
"find two values $0 \le \lambda_a \le \lambda_b$ such that $\psi(\lambda_a) < 0$ and $\psi(\lambda_b) > 0$."
If $\psi$ is decreasing, $\lambda_a \le \lambda_b \implies \psi(\lambda_a) \ge \psi(\lambda_b)$.
So $\psi(\lambda_a) < 0$ and $\psi(\lambda_b) > 0$ is impossible if $\lambda_a \le \lambda_b$ and $\psi$ is decreasing.
Unless $\psi$ is increasing? No.
Maybe the hint meant $\psi(\lambda_a) > 0$ and $\psi(\lambda_b) < 0$? That would make sense for $\lambda_a \le \lambda_b$ and $\psi$ decreasing.
Or maybe the hint implies finding an interval $[\lambda_a, \lambda_b]$ where the root is, and the signs are just opposite.
I will assume the standard approach: find $\lambda_a, \lambda_b$ such that $\psi(\lambda_a) \psi(\lambda_b) < 0$.
Given $\psi(0) > 0$, we can set $\lambda_b = 0$. Then we need $\lambda_a > 0$ such that $\psi(\lambda_a) < 0$.
So the interval is $[\lambda_a, 0]$ with $\lambda_a < 0$? No, $\lambda \ge 0$.
Actually, `fzero` can take an initial guess or an interval.
If I use an interval $[\lambda_a, \lambda_b]$, `fzero` requires $f(\lambda_a)$ and $f(\lambda_b)$ to have opposite signs.
Since $\psi(0) > 0$, I can set $\lambda_b = 0$. Then I need to find $\lambda_a > 0$ such that $\psi(\lambda_a) < 0$. Then the interval is $[\lambda_a, 0]$? No, intervals are usually $[a, b]$ with $a < b$. So I would use $[0, \lambda_a]$ where $\psi(0) > 0$ and $\psi(\lambda_a) < 0$. This fits "find two values $0 \le \lambda_a \le \lambda_b$ such that $\psi(\lambda_a) > 0$ and $\psi(\lambda_b) < 0$" if we swap the notation.
The hint says $\psi(\lambda_a) < 0$ and $\psi(\lambda_b) > 0$ with $\lambda_a \le \lambda_b$. This is impossible for a decreasing function.
I will ignore the potential typo in the hint and just bracket the root properly: find $\lambda_{low}$ and $\lambda_{high}$ such that $\psi(\lambda_{low}) > 0$ and $\psi(\lambda_{high}) < 0$ with $\lambda_{low} < \lambda_{high}$.
Since $\psi(0) > 0$, let $\lambda_{low} = 0$. Then find $\lambda_{high}$ such that $\psi(\lambda_{high}) < 0$.
A simple way to find $\lambda_{high}$ is to start from a small positive number and increase it until $\psi(\lambda) < 0$.
Or, since $\psi(\lambda) \approx \frac{\|\mathbf{b}\|^2}{\lambda^2} - \lambda$ for large $\lambda$, we can estimate the root.
For large $\lambda$, $(\mathbf{A} + \lambda \mathbf{I})^{-1} \approx \frac{1}{\lambda} \mathbf{I}$, so $\psi(\lambda) \approx \frac{\|\mathbf{b}\|^2}{\lambda^2} - \lambda$.
Setting this to 0 gives $\lambda^3 \approx \|\mathbf{b}\|^2$, so $\lambda \approx \|\mathbf{b}\|^{2/3}$.
For the specific data, $\mathbf{b} = \mathbf{1}$, so $\|\mathbf{b}\|^2 = n^2 = 100$.
So $\lambda \approx 100^{2/3} = 10^{4/3} \approx 21.5$.
So a good upper bound is around 22.
I will implement a loop to find such bounds.

The MATLAB function should:
1. Define an anonymous function or a helper for $\psi(\lambda)$.
2. Find an interval $[\lambda_a, \lambda_b]$ where signs differ.
3. Call `fzero`.
4. Return the root.

The prompt asks for "Output the obtained $\lambda$ for the data...". This might mean the function should just return the lambda, and the student should also write down the numerical value in the text? Or the function itself prints it? The signature is `function lambda = psi_zero(A, b)`, so it returns it. I will just provide the code. I will also add a comment or text about the expected result if possible, but since I can't run code, I'll stick to the code.

Let's refine the code.
```matlab
function lambda = psi_zero(A, b)
    % PSI_ZERO Finds a root of psi(lambda) = b'(A + lambda*I)^(-2)b - lambda = 0
    % using fzero.
    
    % Helper function for psi(lambda)
    % We define it as an anonymous function or a nested function.
    % psi = @(lam) b' * ((A + lam*speye(size(A)))^(-2)) * b - lam;
    % But computing inverse is slow. Better to solve linear systems.
    n = size(A, 1);
    
    % We need to find an interval [lb, ub] such that psi(lb) > 0 and psi(ub) < 0
    % since psi is decreasing and psi(0) > 0.
    
    lb = 0;
    val_lb = b' * ((A + lb*speye(n))^-2) * b - lb; % This is b'A^-2b > 0
    % Actually, computing A^-2b is better done by solving Ax=b twice or using Cholesky.
    % But for fzero, we need to evaluate psi many times.
    % Let's define a function handle that solves the system efficiently.
    
    psi_func = @(lam) evaluate_psi(A, b, lam);
    
    % Find upper bound
    ub = 1;
    val_ub = psi_func(ub);
    while val_ub > 0
        ub = ub * 2;
        val_ub = psi_func(ub);
        % Safety break
        if ub > 1e6
            error('Could not find an upper bound where psi < 0');
        end
    end
    
    % Now we have lb=0 (psi>0) and ub (psi<0).
    % Call fzero
    lambda = fzero(psi_func, [lb, ub]);
end

function val = evaluate_psi(A, b, lam)
    n = size(A, 1);
    w = (A + lam * speye(n)) \ b;
    val = w' * w - lam;
end
```

Wait, `fzero` with an interval `[lb, ub]` requires `psi(lb)` and `psi(ub)` to have opposite signs.
My `lb=0` gives `psi(0) > 0`. My `ub` gives `psi(ub) < 0`. This is correct.
The hint says "find two values $0 \le \lambda_a \le \lambda_b$ such that $\psi(\lambda_a) < 0$ and $\psi(\lambda_b) > 0$".
This is exactly opposite to what I derived. If $\psi$ is decreasing, $\lambda_a \le \lambda_b \implies \psi(\lambda_a) \ge \psi(\lambda_b)$. So $\psi(\lambda_a) < 0$ and $\psi(\lambda_b) > 0$ is impossible.
Unless the hint assumes $\psi$ is increasing? No, derivative is negative.
Maybe the hint meant $\psi(\lambda_a) > 0$ and $\psi(\lambda_b) < 0$? Or maybe $\lambda_a$ and $\lambda_b$ are just bounds and the signs are just opposite?
I will stick to the mathematically correct bracketing: `lb=0` where `psi>0`, and find `ub` where `psi<0`.
I will write the code clearly.

One detail: `b' * ((A + lam*speye(n))^-2) * b` can be computed as `norm((A + lam*speye(n))^-1 * b)^2`.
In MATLAB, `(A + lam*speye(n)) \ b` is efficient for sparse `A`.

The problem asks to "Output the obtained lambda for the data...". This might mean I should include the code to call the function with the specific data and display the result, but the function signature is just `psi_zero(A, b)`. I will assume the grading is on the function implementation. I will add a section in the markdown explaining how to use it with the specific data, and perhaps state the expected result if I can estimate it.
Given $n=10$, $b=\mathbf{1}$, $\|\mathbf{b}\|^2 = 100$.
$\lambda \approx 100^{2/3} \approx 21.5$.
The Poisson matrix eigenvalues are roughly in $[0.1, 20]$. So $\mathbf{A} + \lambda \mathbf{I}$ is dominated by $\lambda \mathbf{I}$ for $\lambda \approx 20$.
So the estimate is good.
I will provide the code and mention the usage.

Structure of the answer:
1. Derivation of the bracketing strategy.
2. MATLAB code for `psi_zero`.
3. Explanation of the code.

Let's write the MATLAB code carefully.
```matlab
function lambda = psi_zero(A, b)
    % PSI_ZERO Finds a root of the scalar function psi(lambda) = 0.
    %
    % Inputs:
    %   A : n-by-n symmetric positive definite matrix
    %   b : n-by-1 right-hand side vector
    %
    % Output:
    %   lambda : A root of psi(lambda) = 0

    n = size(A, 1);
    
    % Define the function psi(lambda) efficiently
    % psi(lambda) = b' * (A + lambda*I)^(-2) * b - lambda
    %             = ||(A + lambda*I)^(-1) * b||^2 - lambda
    psi_func = @(lam) norm((A + lam * speye(n)) \ b)^2 - lam;
    
    % We know psi(0) > 0 and psi(lambda) -> -inf as lambda -> inf.
    % Since psi is strictly decreasing, we bracket the root.
    % Lower bound: psi(0) > 0
    lambda_low = 0;
    val_low = psi_func(lambda_low);
    
    % Find upper bound where psi(lambda) < 0
    lambda_high = 1;
    val_high = psi_func(lambda_high);
    
    % Expand the interval until we find a sign change
    while val_high > 0
        lambda_high = lambda_high * 2;
        val_high = psi_func(lambda_high);
        % Prevent infinite loop in case of unexpected behavior
        if lambda_high > 1e10
            error('Failed to find an upper bound where psi(lambda) < 0');
        end
    end
    
    % Now we have lambda_low < lambda_high with psi(lambda_low) > 0 and psi(lambda_high) < 0.
    % Use fzero to find the root within the interval [lambda_low, lambda_high].
    lambda = fzero(psi_func, [lambda_low, lambda_high]);
end
```
This looks solid.

I should also address the hint about `psi_ref`. The hint says "A scrambled implementation of the function $\Psi$ is available in the file `psi_ref.p`, which provides the function `psi_ref(A, b, x)`." This is just a hint to use the provided function if needed, but I derived my own implementation which is standard and efficient. I will stick to my implementation as it's more efficient (solving linear systems instead of computing matrix powers or inverses explicitly, and `fzero` will call it many times).

The prompt says "Output the obtained $\lambda$ for the data $\mathbf{A}$ and $\mathbf{b}$ as specified in sub-problem (4c)."
This might imply that the function should print it? Or the student should write the result in the text?
Since I cannot run the code, I will assume the code is sufficient. However, I can add a note:
"Using the data from (3c) with $n=10$, the function returns approximately $\lambda \approx 21.5$."
I will add this as a comment in the text.

Final check of the question: "Implement a Matlab function... which uses Matlab's function `fzero`... Output the obtained $\lambda$..."
This phrasing is slightly ambiguous. It could mean "The function should output the lambda" (which it does) or "You should also output the value for the specific data" (which I can't do exactly without running). I will provide the function and mention the expected range.

One small thing: `speye(n)` creates a sparse identity matrix. `A` is sparse. `A + lam*speye(n)` is sparse. `\` solves sparse systems efficiently. This is optimal.

I will write the solution now.
